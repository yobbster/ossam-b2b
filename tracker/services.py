"""Transactional business operations. All entry points enforce roles and account scope."""
import csv
import io
import json
import uuid
import hashlib
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from django.core.exceptions import ValidationError, PermissionDenied
from django.db import transaction
from django.db.models import Sum
from django.utils import timezone
from .models import *
from .access import require_role,accounts_for,role

def ensure_account(user,account):
    if not accounts_for(user).filter(pk=account.pk).exists(): raise PermissionDenied

def audit(user,account,action,obj,before=None,after=None):
    return Audit.objects.create(actor=user,account=account,action=action,entity=f'{obj.__class__.__name__}:{obj.pk}',before=before or {},after=after or {})

def snapshot(product):
    return {'product_id':product.pk,'code':product.code,'version':product.version,'name':product.name,'kind':product.kind,'category':product.category,'monthly':str(product.monthly),'currency':product.currency,'speed':product.speed}

def service_snapshot(service):
    return {'reference':service.reference,'version':service.version,'monthly':str(service.monthly),'currency':service.currency,'speed':service.speed,'product':service.product_snapshot,'equipment':service.equipment,'state':service.state,'technical_at':service.technical_at.isoformat(),'billing_date':service.billing_date.isoformat() if service.billing_date else None}

def account_totals(account):
    return list(account.services.filter(state='active').values('currency').annotate(total=Sum('monthly')).order_by('currency'))

@transaction.atomic
def create_change(user, *, account, site, contract, kind, selections, reason, key, cug=None, desired_date=None, feasibility='pending', technical_notes=''):
    require_role(user,'sales','manager','adv')
    account=Account.objects.select_for_update().get(pk=account.pk);ensure_account(user,account)
    fingerprint={'account':account.pk,'site':site.pk,'contract':contract.pk,'cug':cug.pk if cug else None,'kind':kind,'reason':reason,'date':str(desired_date),'selections':[{'product':v['product'].pk,'quantity':v['quantity'],'target':v.get('target').pk if v.get('target') else None} for v in selections]}
    request_hash=hashlib.sha256(json.dumps(fingerprint,sort_keys=True).encode()).hexdigest()
    if ChangeRequest.objects.filter(key=key).exists():
        existing=ChangeRequest.objects.get(key=key)
        if existing.account_id!=account.pk or existing.requested_by_id!=user.pk or existing.request_hash!=request_hash: raise ValidationError('Référence de demande déjà utilisée pour une autre opération.')
        return existing
    if kind not in dict(ChangeRequest.KINDS):raise ValidationError('Parcours inconnu.')
    if site.account_id!=account.pk or contract.account_id!=account.pk:raise ValidationError('Site ou contrat hors du compte.')
    if contract.status!='signed' or not contract.evidence:raise ValidationError('Un contrat signé et vérifié est requis.')
    if cug and (cug.account_id!=account.pk or cug.contract_id!=contract.pk):raise ValidationError('CUG et contrat incompatibles.')
    if kind in ('new_cug','add_lines') and not cug:raise ValidationError('Sélectionner le groupe CUG.')
    if not reason.strip():raise ValidationError('Le besoin doit être décrit.')
    if not selections or sum(s['quantity'] for s in selections)>100:raise ValidationError('Un lot contient de 1 à 100 éléments.')
    change=ChangeRequest.objects.create(account=account,site=site,contract=contract,cug=cug,kind=kind,key=key,request_hash=request_hash,reason=reason,requested_by=user,desired_date=desired_date,feasibility=feasibility,technical_notes=technical_notes,baseline={'totals':[{**v,'total':str(v['total'])} for v in account_totals(account)]})
    used_targets=set()
    for selected in selections:
        product=selected['product'];quantity=selected['quantity'];target=selected.get('target')
        if not product.active or quantity<1:raise ValidationError('Produit ou quantité invalides.')
        if kind in ('new_cug','add_lines') and product.kind!='mobile':raise ValidationError('Un CUG reçoit des produits mobiles B2B.')
        if kind in ('connection','upgrade') and product.kind!='connection':raise ValidationError('Choisir une connexion entreprise.')
        if kind in ('upgrade','migrate'):
            if not target or quantity!=1 or target.pk in used_targets:raise ValidationError('Une cible unique est requise par élément de modification.')
            target=Service.objects.select_for_update().get(pk=target.pk)
            if target.account_id!=account.pk or target.site_id!=site.pk or target.state!='active':raise ValidationError('Service cible non actif ou hors du site.')
            if product.currency!=target.currency:raise ValidationError('La devise du changement doit correspondre à celle du service.')
            if OrderItem.objects.filter(target=target,change__status__in=['draft','approved','partial'],result__in=['pending','failed']).exists():raise ValidationError('Une demande est déjà ouverte sur ce service ; rapprocher avant de continuer.')
            if kind=='upgrade' and (target.kind!='connection' or not product.speed or product.speed<=target.speed):raise ValidationError('Le débit cible doit dépasser le débit actif.')
            if kind=='migrate' and (target.kind!='mobile' or product.kind not in ('mobile','option')):raise ValidationError('Migration simple réservée aux lignes mobiles B2B.')
            if product.kind=='option' and product.category and product.category!=target.category:raise ValidationError('Option incompatible avec la catégorie de cette ligne.')
            used_targets.add(target.pk)
        elif target:raise ValidationError('Une création ne cible pas un service existant.')
        data=snapshot(product)
        if product.kind=='option':
            if product.code in target.product_snapshot.get('options',[]):raise ValidationError('Cette option est déjà appliquée.')
            data={**target.product_snapshot,'monthly':str(target.monthly+product.monthly),'options':target.product_snapshot.get('options',[])+[product.code],'option_detail':snapshot(product)}
        for _ in range(quantity):OrderItem.objects.create(change=change,target=target,expected_version=target.version if target else None,proposed=data)
    audit(user,account,'change.created',change,after={'kind':kind,'items':change.items.count()})
    return change

def threshold_info(change):
    if not change.cug:return None
    group=change.cug;active=group.services.filter(state='active').count()
    pending=change.items.exclude(result='confirmed').filter(target__isnull=True).count()
    return {'active':active,'projected':active+pending,'minimum':group.minimum,'basis':group.count_basis,'shortfall':group.count_basis=='active' and active<group.minimum,'projected_shortfall':group.count_basis=='active' and active+pending<group.minimum}

@transaction.atomic
def approve_change(user,change):
    require_role(user,'adv','manager');ensure_account(user,change.account)
    change=ChangeRequest.objects.select_for_update().get(pk=change.pk)
    if change.status!='draft':return change
    if change.kind in ('connection','upgrade'):
        if change.feasibility=='pending' or not change.technical_notes:raise ValidationError('La faisabilité technique doit être documentée avant validation.')
        if change.feasibility=='onsite' and not change.work_orders.exists():raise ValidationError('Créer l’intervention nécessaire avant validation.')
    if change.cug and change.cug.count_basis!='active':raise ValidationError('Cette base de comptage exige une qualification opérateur ; le moteur MVP ne calcule que le seuil actif de test.')
    info=threshold_info(change)
    if info and info['projected_shortfall']:raise ValidationError('Quantité projetée sous le seuil : revoir l’offre avant validation.')
    change.status='approved';change.approved_by=user;change.save()
    audit(user,change.account,'change.approved',change)
    return change

@transaction.atomic
def confirm_item(user,item,*,reference,source,evidence,technical_at,billing_date=None,billing_source='',equipment=''):
    require_role(user,'adv','tech');ensure_account(user,item.change.account)
    # Serialize at account level first, then request, item and target. One lock order for all callers.
    Account.objects.select_for_update().get(pk=item.change.account_id)
    change=ChangeRequest.objects.select_for_update().get(pk=item.change_id)
    item=OrderItem.objects.select_for_update(of=('self',)).select_related('target').get(pk=item.pk)
    if role(user)=='tech' and not change.work_orders.filter(assigned_to=user).exists():raise PermissionDenied
    if item.result=='confirmed':
        c=item.confirmation
        if (c.reference,c.source,c.evidence,c.technical_at,c.billing_date,c.billing_source)!=(reference,source,evidence,technical_at,billing_date,billing_source):raise ValidationError('Confirmation déjà enregistrée avec une autre preuve ; rapprochement requis.')
        return item.service
    if change.status not in ('approved','partial'):raise ValidationError('Valider la demande avant confirmation.')
    if not all(str(v).strip() for v in [reference,source,evidence]):raise ValidationError('Source, référence et preuve opérateur obligatoires.')
    if not technical_at or technical_at>timezone.now()+timedelta(minutes=5):raise ValidationError('Une date technique passée et confirmée est requise.')
    if billing_date and not billing_source.strip():raise ValidationError('La date financière exige sa propre source.')
    if change.feasibility=='onsite' and (not change.work_orders.exists() or change.work_orders.exclude(status='done').exists()):raise ValidationError('Terminer les interventions requises et leurs tests avant confirmation.')
    data=item.proposed;before={}
    if item.target_id:
        service=Service.objects.select_for_update().get(pk=item.target_id)
        if service.version!=item.expected_version:raise ValidationError('Conflit : le parc a changé. Ne pas écraser l’état actif ; rapprocher la demande.')
        if technical_at<service.technical_at:raise ValidationError('Retour technique antérieur à l’état actuel : rapprochement requis.')
        before=service_snapshot(service)
        service.product_snapshot=data;service.monthly=Decimal(data['monthly']);service.speed=data.get('speed');service.category=data.get('category','');service.version+=1
        service.technical_at=technical_at;service.billing_date=billing_date;service.source=source
        if equipment:service.equipment=equipment
        service.save()
    else:
        service=Service.objects.create(account=change.account,site=change.site,contract=change.contract,cug=change.cug if data['kind']=='mobile' else None,reference=f'SVC-{str(item.key).upper()}',kind=data['kind'],category=data.get('category',''),product_snapshot=data,speed=data.get('speed'),monthly=Decimal(data['monthly']),currency=data['currency'],technical_at=technical_at,billing_date=billing_date,source=source,equipment=equipment)
    c=Confirmation.objects.create(item=item,reference=reference,source=source,evidence=evidence,technical_at=technical_at,billing_date=billing_date,billing_source=billing_source,recorded_by=user)
    ServiceRevision.objects.create(service=service,confirmation=c,before=before,after=service_snapshot(service))
    item.result='confirmed';item.service=service;item.failure='';item.save()
    change.status='applied' if not change.items.exclude(result='confirmed').exists() else 'partial';change.save()
    info=threshold_info(change)
    if info and info['shortfall']:
        Alert.objects.update_or_create(key=f'threshold:{change.cug_id}',defaults={'account':change.account,'kind':'threshold','title':'CUG sous le seuil effectif','details':f"{info['active']} lignes actives / minimum {info['minimum']}. Aucun tarif réel recalculé. Décision ADV à obtenir.",'owner':change.account.owner,'next_action':'Confirmer le traitement commercial du seuil','due':timezone.localdate()+timedelta(days=1),'status':'open'})
    elif info:
        Alert.objects.filter(key=f'threshold:{change.cug_id}').update(status='closed')
    audit(user,change.account,'service.confirmed',service,before,service_snapshot(service))
    return service

@transaction.atomic
def fail_item(user,item,reason):
    require_role(user,'adv','tech');ensure_account(user,item.change.account)
    Account.objects.select_for_update().get(pk=item.change.account_id)
    change=ChangeRequest.objects.select_for_update().get(pk=item.change_id)
    item=OrderItem.objects.select_for_update().get(pk=item.pk)
    if role(user)=='tech' and not change.work_orders.filter(assigned_to=user).exists():raise PermissionDenied
    if change.status not in ('approved','partial') or item.result=='confirmed':raise ValidationError('Cet élément ne peut pas être marqué en échec.')
    if not reason.strip():raise ValidationError('Décrire le blocage et la prochaine action.')
    item.result='failed';item.failure=reason;item.save()
    audit(user,change.account,'item.failed',item,after={'reason':reason})

@transaction.atomic
def submit_report(user,visit,*,version,report,next_action,next_due,key):
    require_role(user,'sales','manager','tech');ensure_account(user,visit.account)
    payload={'visit':visit.pk,'version':version,'report':report,'next_action':next_action,'next_due':str(next_due)}
    digest=hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()
    # Lock account ensures same-key retries cannot race before the unique insert.
    Account.objects.select_for_update().get(pk=visit.account_id)
    old=SyncOperation.objects.filter(key=key).first()
    if old:
        if old.user_id!=user.pk or old.payload_hash!=digest:raise ValidationError('Clé de synchronisation déjà utilisée pour une autre opération.')
        return old.result
    visit=Visit.objects.select_for_update().get(pk=visit.pk)
    if user not in [visit.owner,visit.technician] and role(user) not in ('manager','admin'):raise PermissionDenied
    if visit.version!=version:raise ValidationError('Conflit de version : relire la visite et conserver votre brouillon avant nouvelle soumission.')
    if not report.strip() or not next_action.strip() or not next_due:raise ValidationError('Résultat, prochaine action et échéance requis.')
    before={'report':visit.report,'status':visit.status,'version':visit.version}
    visit.report=report;visit.next_action=next_action;visit.next_due=next_due;visit.status='done';visit.version+=1;visit.save()
    result={'id':visit.pk,'version':visit.version,'status':'synchronisé'}
    SyncOperation.objects.create(key=key,user=user,payload_hash=digest,result=result)
    audit(user,visit.account,'visit.reported',visit,before,{'report':report,'next_action':next_action,'version':visit.version})
    return result

@transaction.atomic
def import_revenue(user,content):
    require_role(user,'analyst','adv','manager')
    if len(content)>2_000_000:raise ValidationError('Fichier limité à 2 Mo.')
    digest=hashlib.sha256(content).hexdigest()
    if ImportBatch.objects.filter(digest=digest).exists():return {'duplicate':True,'rows':0}
    try:reader=csv.DictReader(io.StringIO(content.decode('utf-8-sig')))
    except UnicodeDecodeError:raise ValidationError('Fichier UTF-8 attendu.')
    required={'account_ref','period','product','amount','currency','source','usage','usage_unit'}
    if not required.issubset(set(reader.fieldnames or [])):raise ValidationError('Colonnes CSV attendues : '+', '.join(sorted(required)))
    errors=[];records=[];seen=set()
    for i,row in enumerate(reader,2):
        if i>1001:raise ValidationError('Maximum 1 000 lignes par import.')
        try:
            account=accounts_for(user).get(external_id=row['account_ref']);period=date.fromisoformat(row['period'])
            if period.day!=1:raise ValueError('période mensuelle au premier du mois')
            amount=Decimal(row['amount']);usage=Decimal(row['usage']) if row['usage'] else None
            if not amount.is_finite() or (usage is not None and (not usage.is_finite() or usage<0)):raise ValueError('montant ou usage invalide')
            if abs(amount)>=Decimal('1000000000000') or amount.as_tuple().exponent < -2:raise ValueError('montant hors limites ou plus de deux décimales')
            if usage is not None and (usage>=Decimal('1000000000000') or usage.as_tuple().exponent < -2):raise ValueError('usage hors limites')
            if any(len(row[k])>limit for k,limit in [('product',80),('currency',8),('source',160),('usage_unit',20)]):raise ValueError('champ trop long')
            if not all(row[k].strip() for k in ['product','currency','source']):raise ValueError('produit/devise/source requis')
            if usage is not None and not row['usage_unit'].strip():raise ValueError('unité d’usage requise')
            values={'account':account,'period':period,'product':row['product'].strip(),'currency':row['currency'].strip(),'source':row['source'].strip()}
            ident=tuple(str(v) for v in values.values())
            if ident in seen:raise ValueError('doublon dans le fichier')
            seen.add(ident);records.append((values,amount,usage,row['usage_unit'].strip()))
        except (ValueError,InvalidOperation,Account.DoesNotExist) as exc:errors.append(f'Ligne {i} : référence, période ou valeur invalide ({exc}).')
    if errors:raise ValidationError(errors[:15])
    if not records:raise ValidationError('Aucune donnée à importer.')
    batch,created=ImportBatch.objects.get_or_create(digest=digest,defaults={'user':user,'rows':len(records)})
    if not created:return {'duplicate':True,'rows':0}
    for values,amount,usage,unit in records:
        row,_=Revenue.objects.update_or_create(**values,defaults={'amount':amount,'usage':usage,'usage_unit':unit})
        audit(user,values['account'],'revenue.imported',row,after={'batch':batch.pk,'period':str(values['period'])})
    detect_drops({v['account'].pk for v,*_ in records})
    return {'duplicate':False,'rows':len(records)}

def detect_drops(account_ids):
    for account in Account.objects.filter(pk__in=account_ids):
        groups=account.revenues.values('product','currency','source').distinct()
        for group in groups:
            rows=list(account.revenues.filter(**group).order_by('-period')[:2])
            if len(rows)<2:continue
            current,prior=rows
            first_current=current.period.replace(day=1)
            if (first_current-timedelta(days=1)).replace(day=1)!=prior.period:continue
            for metric in ['amount','usage']:
                now=getattr(current,metric);before=getattr(prior,metric)
                if metric=='usage' and (not current.usage_unit or current.usage_unit!=prior.usage_unit):continue
                if now is not None and before is not None and before>0 and now<before*Decimal('.8'):
                    drop=(1-now/before)*100;key=f'{metric}:{account.pk}:{current.product}:{current.currency}:{current.source}:{current.period}'
                    Alert.objects.update_or_create(key=key[:160],defaults={'account':account,'kind':'revenue' if metric=='amount' else 'usage','title':f"Baisse {'de revenu' if metric=='amount' else 'd’usage'} de {drop:.0f} %",'details':f'{prior.period} : {before} ; {current.period} : {now}. Produit {current.product}, source {current.source}. Prix, saisonnalité et incidents à vérifier ; aucune cause concurrentielle présumée.','owner':account.owner,'next_action':'Vérifier la cause avec le client et les sources','due':timezone.localdate()+timedelta(days=3)})
