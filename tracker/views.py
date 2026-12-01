import csv,io,json,uuid,hashlib
from datetime import date,timedelta
from decimal import Decimal
from functools import wraps
from django import forms
from django.contrib import messages
from django.contrib.auth import authenticate,login,get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.cache import cache
from django.core.exceptions import ValidationError,PermissionDenied
from django.db import transaction,connection,IntegrityError
from django.db.models import Sum,Q,Count
from django.http import JsonResponse,HttpResponse,HttpResponseBadRequest,FileResponse
from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST,require_GET
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import *
from .forms import *
from .access import role,require_role,accounts_for,can_price
from . import services as domain

def account_for(request,pk):return get_object_or_404(accounts_for(request.user),pk=pk)
def action_error(request,exc):messages.error(request,' '.join(exc.messages) if isinstance(exc,ValidationError) else str(exc))

@login_required
def dashboard(request):
    accounts=accounts_for(request.user);today=timezone.localdate()
    visits=Visit.objects.filter(account__in=accounts).select_related('account','site','owner').order_by('scheduled_at')
    return render(request,'dashboard.html',{'title':'Vue d’ensemble','active':'dashboard','account_count':accounts.count(),'service_count':Service.objects.filter(account__in=accounts,state='active').count(),'pending_count':ChangeRequest.objects.filter(account__in=accounts).exclude(status='applied').count(),'alert_count':Alert.objects.filter(account__in=accounts).exclude(status='closed').count(),'visits':visits.filter(scheduled_at__date__gte=today)[:5],'changes':ChangeRequest.objects.filter(account__in=accounts).select_related('account','site').order_by('-updated_at')[:5],'alerts':Alert.objects.filter(account__in=accounts).exclude(status='closed')[:3],'totals':list(Service.objects.filter(account__in=accounts,state='active').values('currency').annotate(total=Sum('monthly'))) if can_price(request.user) else [],'renewals':Contract.objects.filter(account__in=accounts,status='signed',end_date__lte=today+timedelta(days=90)).select_related('account').order_by('end_date')[:5]})

@login_required
def accounts(request):
    rows=accounts_for(request.user).select_related('owner').annotate(site_count=Count('sites',distinct=True),service_count=Count('services',distinct=True))
    q=request.GET.get('q','').strip()
    if q:rows=rows.filter(Q(name__icontains=q)|Q(external_id__icontains=q)|Q(sector__icontains=q))
    if request.GET.get('segment'):rows=rows.filter(segment=request.GET['segment'])
    return render(request,'accounts.html',{'title':'Entreprises & sites','active':'accounts','accounts':rows.order_by('name'),'q':q})

@login_required
def account_detail(request,pk):
    account=account_for(request,pk)
    return render(request,'account.html',{'title':account.name,'active':'accounts','account':account,'totals':domain.account_totals(account) if can_price(request.user) else [],'audit':account.audit_set.select_related('actor').order_by('-created_at')[:12],'owner_choices':get_user_model().objects.filter(is_active=True,profile__role__in=['sales','manager']).order_by('username') if role(request.user) in ('admin','manager') else []})

CREATE_FORMS={'account':(AccountForm,('sales','manager','adv'),'Nouvelle entreprise'),'site':(SiteForm,('sales','manager','adv'),'Ajouter un site'),'contact':(ContactForm,('sales','manager','adv','quality'),'Ajouter un contact'),'opportunity':(OpportunityForm,('sales','manager'),'Nouvelle opportunité'),'visit':(VisitForm,('sales','manager'),'Planifier une visite'),'contract':(ContractForm,('adv',),'Contrat ou avenant'),'cug':(CUGForm,('adv',),'Groupe CUG'),'ticket':(TicketForm,('sales','support','adv','manager'),'Incident / service après-vente'),'competition':(CompetitionForm,('sales','manager','analyst'),'Observation concurrentielle')}

@login_required
def create_record(request,kind,pk=None):
    if kind not in CREATE_FORMS:return HttpResponseBadRequest()
    cls,roles,title=CREATE_FORMS[kind];require_role(request.user,*roles)
    account=account_for(request,pk) if pk else None
    if kind!='account' and not account:return HttpResponseBadRequest()
    kwargs={}
    if kind in ['contract','cug','visit','ticket']:kwargs['account']=account
    if kind=='visit':kwargs['user']=request.user
    form=cls(request.POST or None,**kwargs)
    if request.method=='POST' and form.is_valid():
        try:
            with transaction.atomic():
                obj=form.save(commit=False)
                if kind=='account':obj.owner=request.user
                else:obj.account=account
                if kind in ['visit','ticket']:obj.owner=request.user
                if kind=='contract' and obj.status=='signed':obj.checked_by=request.user
                obj.save();domain.audit(request.user,obj if kind=='account' else account,'record.created',obj)
            messages.success(request,'Enregistrement créé.')
            return redirect('account',pk=obj.pk if kind=='account' else account.pk)
        except IntegrityError:form.add_error(None,'Cette référence ou ce nom existe déjà. Rechercher le compte ou le site avant de créer un doublon.')
    return render(request,'form.html',{'title':title,'form':form,'account':account,'active':'accounts','hint':'Le compte et ses références sont réutilisés pour toutes les ventes additionnelles.'})

@login_required
def offer_create(request,pk,parent=None):
    require_role(request.user,'sales','manager','adv');account=account_for(request,pk)
    old=get_object_or_404(Offer,pk=parent,account=account) if parent else None
    form=OfferForm(request.POST or None,account=account)
    if request.method=='POST' and form.is_valid():
        d=form.cleaned_data
        with transaction.atomic():
            Account.objects.select_for_update().get(pk=pk)
            version=1 if not old else (Offer.objects.filter(reference=old.reference).aggregate(n=models.Max('version'))['n']+1)
            offer=Offer.objects.create(account=account,opportunity=d['opportunity'],reference=old.reference if old else 'OFF-'+uuid.uuid4().hex[:10].upper(),version=version,currency=d['product'].currency,terms=d['terms'],valid_until=d['valid_until'])
            for p,q in [(d['product'],d['quantity']),(d['product2'],d['quantity2'])]:
                if p:OfferLine.objects.create(offer=offer,product=p,quantity=q,snapshot=domain.snapshot(p))
            domain.audit(request.user,account,'offer.versioned',offer,after={'version':version})
        return redirect('account',pk=pk)
    return render(request,'form.html',{'title':'Réviser l’offre' if old else 'Préparer une offre B2B','form':form,'account':account,'active':'pipeline','hint':'Une version envoyée reste figée. La révision crée une nouvelle version ; les conditions de quantité et remises doivent être décrites et validées par l’ADV.'})

@login_required
@require_POST
def offer_action(request,pk,action):
    offer=get_object_or_404(Offer,pk=pk,account__in=accounts_for(request.user))
    require_role(request.user,*(['adv','manager'] if action=='accept' else ['sales','adv','manager']))
    with transaction.atomic():
        offer=Offer.objects.select_for_update().get(pk=pk)
        if action=='send' and offer.status=='draft':offer.status='sent'
        elif action=='accept' and offer.status=='sent' and offer.valid_until and offer.valid_until>=timezone.localdate():offer.status='accepted'
        else:messages.error(request,'Transition refusée ou offre expirée.');return redirect('account',pk=offer.account_id)
        offer.save();domain.audit(request.user,offer.account,'offer.'+action,offer)
    return redirect('account',pk=offer.account_id)

@login_required
def pipeline(request):
    accounts=accounts_for(request.user)
    return render(request,'pipeline.html',{'title':'Opportunités','active':'pipeline','stages':[(key,label,Opportunity.objects.filter(account__in=accounts,stage=key).select_related('account').order_by('target_date')) for key,label in Opportunity._meta.get_field('stage').choices],'accounts':accounts})

@login_required
def agenda(request):
    visits=Visit.objects.filter(account__in=accounts_for(request.user)).select_related('account','site','owner','technician').order_by('scheduled_at')
    return render(request,'agenda.html',{'title':'Agenda terrain','active':'agenda','visits':visits,'accounts':accounts_for(request.user)})

@login_required
def catalogue(request):return render(request,'catalogue.html',{'title':'Catalogue B2B','active':'catalogue','products':Product.objects.filter(active=True).order_by('kind','monthly')})

@login_required
def product_create(request):
    require_role(request.user,'adv');form=ProductForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        obj=form.save();domain.audit(request.user,None,'catalogue.version_created',obj,after=domain.snapshot(obj));return redirect('catalogue')
    return render(request,'form.html',{'title':'Créer une version de produit B2B','active':'catalogue','form':form,'hint':'Pour un changement de tarif, créer une nouvelle version du code produit. Les anciennes offres et services gardent leurs conditions figées.'})

@login_required
def document_upload(request,pk):
    require_role(request.user,'sales','manager','adv');account=account_for(request,pk);form=DocumentForm(request.POST or None,request.FILES or None)
    if request.method=='POST' and form.is_valid():
        obj=form.save(commit=False);obj.account=account;obj.uploaded_by=request.user;obj.digest=hashlib.sha256(obj.file.read()).hexdigest();obj.file.seek(0);obj.save();domain.audit(request.user,account,'document.uploaded',obj,after={'sha256':obj.digest});return redirect('account',pk=pk)
    return render(request,'form.html',{'title':'Joindre un document PDF','active':'accounts','form':form,'account':account,'hint':'Contrat, avenant ou justificatif. Le dépôt seul ne valide pas une signature ; la vérification humaine doit rester explicite.'})

@login_required
def document_download(request,pk):
    require_role(request.user,'sales','manager','adv','quality','support');obj=get_object_or_404(Document,pk=pk,account__in=accounts_for(request.user));response=FileResponse(obj.file.open('rb'),as_attachment=True,filename=f'document-{obj.pk}.pdf');response['Cache-Control']='private, no-store';return response

@login_required
def account_import(request):
    require_role(request.user,'manager','adv')
    class ImportForm(forms.Form):file=forms.FileField(label='Entreprises CSV UTF-8 (référence, nom, segment, secteur)')
    form=ImportForm(request.POST or None,request.FILES or None)
    if request.method=='POST' and form.is_valid():
        f=form.cleaned_data['file']
        try:
            if f.size>2_000_000:raise ValidationError('Maximum 2 Mo.')
            reader=csv.DictReader(io.StringIO(f.read().decode('utf-8-sig')))
            if not {'reference','nom','segment','secteur'}.issubset(set(reader.fieldnames or [])):raise ValidationError('Colonnes : reference,nom,segment,secteur.')
            rows=list(reader)
            if not rows or len(rows)>1000:raise ValidationError('Un import contient entre 1 et 1 000 lignes.')
            with transaction.atomic():
                for n,r in enumerate(rows,2):
                    if not r['nom'].strip() or not r['reference'].strip() or r['segment'] not in ['PME','Grand compte','Prospect']:raise ValidationError(f'Ligne {n} : nom, référence et segment valides requis.')
                    existing=Account.objects.filter(external_id=r['reference']).first()
                    if existing:
                        domain.ensure_account(request.user,existing)
                        if (existing.name,existing.segment,existing.sector)!=(r['nom'],r['segment'],r['secteur']):raise ValidationError(f'Ligne {n} : compte existant différent ; rapprocher manuellement.')
                        continue
                    obj=Account(name=r['nom'],external_id=r['reference'],segment=r['segment'],sector=r['secteur'],owner=request.user)
                    obj.normalized_name=''.join(c for c in __import__('unicodedata').normalize('NFKD',obj.name.casefold()) if not __import__('unicodedata').combining(c)).strip()
                    obj.full_clean();obj.save();domain.audit(request.user,obj,'account.imported',obj)
            messages.success(request,f'{len(rows)} lignes contrôlées ; comptes identiques conservés sans doublon.');return redirect('accounts')
        except (ValidationError,UnicodeDecodeError,IntegrityError) as exc:form.add_error(None,' '.join(exc.messages) if isinstance(exc,ValidationError) else 'Import UTF-8 invalide ou doublon ; aucun compte créé.')
    return render(request,'form.html',{'title':'Importer des entreprises','form':form,'active':'accounts','hint':'Import atomique et contrôlé : une erreur refuse le lot complet. Les références existantes identiques sont ignorées ; les divergences doivent être rapprochées.'})

@login_required
def changes(request):
    rows=ChangeRequest.objects.filter(account__in=accounts_for(request.user)).select_related('account','site').order_by('-created_at')
    return render(request,'changes.html',{'title':'Commandes & parc','active':'changes','changes':rows,'accounts':accounts_for(request.user)})

@login_required
def change_create(request,pk):
    require_role(request.user,'sales','manager','adv');account=account_for(request,pk)
    form=ChangeForm(request.POST or None,account=account)
    if request.method=='POST' and form.is_valid():
        d=form.cleaned_data
        selected=[{'product':d['product'],'quantity':1,'target':t} for t in d['targets']] if d['targets'] else [{'product':d['product'],'quantity':d['quantity']}]
        if d['product2']:selected.append({'product':d['product2'],'quantity':d['quantity2']})
        try:
            obj=domain.create_change(request.user,account=account,site=d['site'],contract=d['contract'],kind=d['kind'],selections=selected,reason=d['reason'],key=d['key'],cug=d['cug'],desired_date=d['desired_date'])
            return redirect('change',pk=obj.pk)
        except ValidationError as exc:form.add_error(None,exc)
    return render(request,'form.html',{'title':'Nouvelle demande commerciale','form':form,'account':account,'active':'changes','hint':'Le parc actif reste inchangé jusqu’aux confirmations opérateur. Pour un nouveau CUG, créer d’abord le groupe et son contrat ; pour un ajout, sélectionner les références existantes.'})

@login_required
def change_detail(request,pk):
    change=get_object_or_404(ChangeRequest.objects.select_related('account','site','contract','cug'),pk=pk,account__in=accounts_for(request.user))
    items=change.items.select_related('target','service').order_by('pk');impact={}
    for item in items:
        currency=item.proposed['currency'];impact[currency]=impact.get(currency,Decimal(0))+Decimal(item.proposed['monthly'])-(item.target.monthly if item.target_id and item.result!='confirmed' else Decimal(item.service.revisions.get(confirmation__item=item).before.get('monthly','0')) if item.result=='confirmed' and item.target_id else Decimal(0))
    return render(request,'change.html',{'title':f'Demande CHG-{change.pk:04}','active':'changes','change':change,'items':items,'confirmed':items.filter(result='confirmed').count(),'failed':items.filter(result='failed').count(),'threshold':domain.threshold_info(change),'impact':impact if can_price(request.user) else {},'totals':domain.account_totals(change.account) if can_price(request.user) else []})

@login_required
@require_POST
def approve(request,pk):
    change=get_object_or_404(ChangeRequest,pk=pk,account__in=accounts_for(request.user))
    try:domain.approve_change(request.user,change);messages.success(request,'Demande validée. Aucun élément du parc n’a été activé par cette validation.')
    except ValidationError as exc:action_error(request,exc)
    return redirect('change',pk=pk)

@login_required
def confirmation(request,pk):
    require_role(request.user,'adv','tech');item=get_object_or_404(OrderItem,pk=pk,change__account__in=accounts_for(request.user))
    if role(request.user)=='tech' and not item.change.work_orders.filter(assigned_to=request.user).exists():raise PermissionDenied
    form=ConfirmForm(request.POST or None,initial={'technical_at':timezone.localtime().strftime('%Y-%m-%dT%H:%M')})
    if request.method=='POST' and form.is_valid():
        try:domain.confirm_item(request.user,item,**form.cleaned_data);messages.success(request,'Confirmation appliquée et historisée.');return redirect('change',pk=item.change_id)
        except ValidationError as exc:form.add_error(None,exc)
    return render(request,'form.html',{'title':f'Confirmer l’élément {item.pk}','form':form,'account':item.change.account,'active':'changes','hint':'Renseigner une preuve opérateur réelle en exploitation. En démonstration, indiquer explicitement « FICTIF ». Une date financière inconnue doit rester vide.'})

@login_required
@require_POST
def failure(request,pk):
    item=get_object_or_404(OrderItem,pk=pk,change__account__in=accounts_for(request.user))
    try:domain.fail_item(request.user,item,request.POST.get('reason',''));messages.success(request,'Échec enregistré, élément non appliqué au parc.')
    except ValidationError as exc:action_error(request,exc)
    return redirect('change',pk=item.change_id)

@login_required
def edit_record(request,kind,pk):
    configs={'feasibility':(ChangeRequest,FeasibilityForm,('tech','adv'),'Faisabilité technique'),'work':(WorkOrder,WorkOrderForm,('tech','adv'),'Intervention'),'alert':(Alert,AlertForm,('analyst','sales','adv','manager'),'Instruire l’alerte'),'opportunity':(Opportunity,OpportunityForm,('sales','manager'),'Actualiser l’opportunité'),'ticket':(Ticket,TicketForm,('sales','support','adv','manager'),'Traiter l’incident'),'quality':(QualityCheck,QualityForm,('quality',),'Vérification indépendante')}
    if kind not in configs:return HttpResponseBadRequest()
    model,cls,roles,title=configs[kind];require_role(request.user,*roles)
    obj=get_object_or_404(model,pk=pk);account=obj.change.account if kind=='work' else obj.account
    domain.ensure_account(request.user,account)
    if kind=='work' and role(request.user)=='tech' and obj.assigned_to_id!=request.user.pk:raise PermissionDenied
    if kind=='feasibility' and role(request.user)=='tech' and not obj.work_orders.filter(assigned_to=request.user).exists():raise PermissionDenied
    if kind=='feasibility' and obj.status!='draft':messages.error(request,'Étude figée après validation.');return redirect('change',pk=pk)
    kwargs={'account':account} if kind in ('quality','ticket') else {}
    form=cls(request.POST or None,instance=obj,**kwargs)
    if kind=='work' and role(request.user)=='tech':form.fields['assigned_to'].disabled=True
    if kind=='quality':
        form.fields['visit'].disabled=True;form.fields['contact'].disabled=True
    if request.method=='POST' and form.is_valid():
        with transaction.atomic():
            saved=form.save();domain.audit(request.user,account,'record.updated',saved,after={'fields':form.changed_data})
            if kind=='work' and saved.reception=='disputed':
                Ticket.objects.get_or_create(account=account,title=f'Réception contestée · intervention {saved.pk}',defaults={'owner':account.owner,'due':timezone.localdate()+timedelta(days=1),'priority':'high','notes':saved.tests+' — rapprocher confirmation client et résultats techniques.'})
        messages.success(request,'Modification enregistrée.')
        return redirect('change',pk=obj.change_id if kind=='work' else obj.pk) if kind in ('work','feasibility') else redirect('account',pk=account.pk)
    return render(request,'form.html',{'title':title,'form':form,'account':account,'active':'operations' if kind=='work' else 'accounts'})

@login_required
def work_create(request,pk):
    require_role(request.user,'adv');change=get_object_or_404(ChangeRequest,pk=pk,account__in=accounts_for(request.user))
    form=WorkOrderForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        obj=form.save(commit=False);obj.change=change;obj.save();domain.audit(request.user,change.account,'work.created',obj);return redirect('change',pk=pk)
    return render(request,'form.html',{'title':'Préparer une intervention','form':form,'active':'operations','account':change.account})

@login_required
def operations(request):
    accounts=accounts_for(request.user);work=WorkOrder.objects.filter(change__account__in=accounts).select_related('change__account','assigned_to').order_by('scheduled_at')
    if role(request.user)=='tech':work=work.filter(assigned_to=request.user)
    return render(request,'operations.html',{'title':'Réalisation & support','active':'operations','work_orders':work,'tickets':Ticket.objects.filter(account__in=accounts).select_related('account','owner').order_by('due')})

@login_required
def intelligence(request):
    require_role(request.user,'analyst','sales','manager','adv');accounts=accounts_for(request.user)
    if request.method=='POST':
        file=request.FILES.get('file')
        try:
            if not file:raise ValidationError('Choisir un fichier CSV.')
            if file.size>2_000_000:raise ValidationError('Fichier limité à 2 Mo.')
            result=domain.import_revenue(request.user,file.read());messages.success(request,'Lot déjà importé, aucun doublon.' if result['duplicate'] else f"{result['rows']} lignes importées et rapprochées.")
        except ValidationError as exc:action_error(request,exc)
        return redirect('intelligence')
    return render(request,'intelligence.html',{'title':'Revenu & signaux','active':'intelligence','alerts':Alert.objects.filter(account__in=accounts).select_related('account').order_by('status','due'),'revenues':Revenue.objects.filter(account__in=accounts).select_related('account').order_by('-period')[:40],'competition':Competition.objects.filter(account__in=accounts).select_related('account').order_by('-created_at')[:20]})

@login_required
def quality(request):
    checks=QualityCheck.objects.filter(account__in=accounts_for(request.user)).select_related('account','reviewer','contact')
    if role(request.user)=='sales':checks=checks.filter(visit__owner=request.user)
    if role(request.user)=='tech':raise PermissionDenied
    return render(request,'quality.html',{'title':'Qualité indépendante','active':'quality','checks':checks,'accounts':accounts_for(request.user)})

@login_required
def quality_create(request,pk):
    require_role(request.user,'quality');account=account_for(request,pk);form=QualityForm(request.POST or None,account=account)
    if request.method=='POST' and form.is_valid():
        d=form.cleaned_data
        if d['visit'] and d['visit'].owner_id==request.user.pk:form.add_error(None,'Le contrôleur doit être indépendant de la déclaration.')
        else:
            obj=form.save(commit=False);obj.account=account;obj.reviewer=request.user;obj.declaration=d['visit'].report if d['visit'] else 'Contrôle du dossier, hors visite';obj.save();domain.audit(request.user,account,'quality.created',obj);return redirect('quality')
    return render(request,'form.html',{'title':'Ouvrir une contre-vérification','form':form,'active':'quality','account':account,'hint':'Utiliser un contact validé et conserver le retour indépendant. L’absence de preuve ne démontre pas une faute.'})

@login_required
@require_POST
def validate_contact(request,pk):
    require_role(request.user,'quality','adv');contact=get_object_or_404(Contact,pk=pk,account__in=accounts_for(request.user));contact.validated=True;contact.save();domain.audit(request.user,contact.account,'contact.validated',contact);return redirect('account',pk=contact.account_id)

@login_required
@require_POST
def quality_reply(request,pk):
    obj=get_object_or_404(QualityCheck,pk=pk,account__in=accounts_for(request.user));require_role(request.user,'sales','manager')
    if not obj.visit or obj.visit.owner_id!=request.user.pk:raise PermissionDenied
    reply=request.POST.get('reply','').strip()
    if reply:obj.reply=reply;obj.save(update_fields=['reply','updated_at']);domain.audit(request.user,obj.account,'quality.reply',obj,after={'reply':reply})
    return redirect('quality')

@login_required
def map_page(request):
    from django.conf import settings
    return render(request,'map.html',{'title':'Cartographie B2B','active':'map','missing':Site.objects.filter(account__in=accounts_for(request.user),latitude__isnull=True).count(),'map_config':{'url':settings.MAP_TILE_URL,'attribution':settings.MAP_ATTRIBUTION}})

@login_required
@require_GET
def map_data(request):
    ids=list(Site.objects.filter(account__in=accounts_for(request.user)).values_list('pk',flat=True));params=[ids]
    where='s.id = ANY(%s) AND s.location IS NOT NULL'
    if request.GET.get('coverage'):
        where+=' AND s.coverage = %s';params.append(request.GET['coverage'])
    if request.GET.get('radius'):
        try:
            radius=float(request.GET['radius']);lat=float(request.GET.get('lat','-11.66'));lon=float(request.GET.get('lon','27.48'))
            if not (0<radius<=200000 and -90<=lat<=90 and -180<=lon<=180):raise ValueError()
        except ValueError:return JsonResponse({'error':'Rayon (1 à 200 000 m) et coordonnées invalides.'},status=400)
        where+=' AND ST_DWithin(s.location, ST_SetSRID(ST_MakePoint(%s,%s),4326)::geography, %s)';params.extend([lon,lat,radius])
    with connection.cursor() as cur:
        cur.execute('SELECT s.id,s.name,a.name,a.id,s.coverage,s.position_source,ST_AsGeoJSON(s.location::geometry) FROM tracker_site s JOIN tracker_account a ON a.id=s.account_id WHERE '+where+' ORDER BY a.name,s.name LIMIT 5000',params)
        features=[{'type':'Feature','geometry':json.loads(r[6]),'properties':{'id':r[0],'site':r[1],'account':r[2],'account_id':r[3],'coverage':r[4],'source':r[5]}} for r in cur.fetchall()]
    return JsonResponse({'type':'FeatureCollection','features':features})

@login_required
def export_accounts(request):
    require_role(request.user,'manager','adv','analyst');response=HttpResponse(content_type='text/csv; charset=utf-8');response['Content-Disposition']='attachment; filename="entreprises.csv"';response.write('\ufeff');writer=csv.writer(response);writer.writerow(['reference','entreprise','segment','secteur','responsable'])
    for a in accounts_for(request.user).select_related('owner').order_by('name'):
        values=[a.external_id,a.name,a.segment,a.sector,a.owner.username];writer.writerow(["'"+v if v.lstrip().startswith(('=','+','-','@')) or v.startswith(('\t','\r','\n')) else v for v in values])
    return response

class TeamForm(forms.Form):
    username=forms.CharField(label='Identifiant',max_length=100)
    name=forms.CharField(label='Nom affiché',max_length=100)
    role=forms.ChoiceField(label='Rôle',choices=Profile.ROLES)
    password=forms.CharField(label='Mot de passe initial',widget=forms.PasswordInput)
    def clean_password(self):p=self.cleaned_data['password'];validate_password(p);return p

@login_required
def team(request):
    require_role(request.user,'manager');form=TeamForm(request.POST or None)
    if request.method=='POST':
        require_role(request.user,'admin')
        if form.is_valid():
            d=form.cleaned_data
            if get_user_model().objects.filter(username=d['username']).exists():form.add_error('username','Identifiant déjà utilisé.')
            else:
                with transaction.atomic():
                    u=get_user_model().objects.create_user(d['username'],first_name=d['name'],password=d['password']);Profile.objects.create(user=u,role=d['role']);domain.audit(request.user,None,'user.created',u,after={'role':d['role']})
                return redirect('team')
    return render(request,'team.html',{'title':'Équipe & accès','active':'team','form':form,'users':get_user_model().objects.select_related('profile').order_by('username')})

@login_required
@require_POST
def reassign(request,pk):
    require_role(request.user,'manager');account=account_for(request,pk)
    owner=get_object_or_404(get_user_model(),pk=request.POST.get('owner'),is_active=True)
    if role(owner) not in ('sales','manager','admin'):raise PermissionDenied
    with transaction.atomic():
        a=Account.objects.select_for_update().get(pk=pk);old=a.owner_id;a.owner=owner;a.version+=1;a.save()
        # Existing appointments retain their participants; future follow-up ownership changes with the account.
        Alert.objects.filter(account=a).exclude(status='closed').update(owner=owner)
        domain.audit(request.user,a,'account.reassigned',a,{'owner':old},{'owner':owner.pk,'open_visits':a.visits.exclude(status__in=['done','cancelled']).count()})
    messages.success(request,'Portefeuille réaffecté. Visites et engagements conservés ; revoir les rendez-vous existants.')
    return redirect('account',pk=pk)

@login_required
@require_POST
def deactivate(request,pk):
    require_role(request.user,'admin');u=get_object_or_404(get_user_model(),pk=pk)
    if u.pk==request.user.pk:messages.error(request,'Ne pas désactiver votre propre accès.')
    else:u.is_active=False;u.save();domain.audit(request.user,None,'user.deactivated',u);messages.success(request,'Accès désactivé ; les requêtes et synchronisations suivantes seront refusées.')
    return redirect('team')

def field_auth(view):
    @wraps(view)
    def wrapped(request,*args,**kwargs):
        if not request.user.is_authenticated:return JsonResponse({'error':'Connexion requise.'},status=401)
        try:require_role(request.user,'sales','manager');return view(request,*args,**kwargs)
        except ValidationError as exc:return JsonResponse({'error':' '.join(exc.messages)},status=409)
    return wrapped

@ensure_csrf_cookie
@require_GET
def field_session(request):
    if not request.user.is_authenticated:return JsonResponse({'authenticated':False})
    require_role(request.user,'sales','manager')
    return JsonResponse({'authenticated':True,'user':{'id':request.user.pk,'name':request.user.first_name or request.user.username},'demo':__import__('django.conf',fromlist=['settings']).settings.DEMO_MODE})

def parse_json(request):
    try:
        d=json.loads(request.body)
        if not isinstance(d,dict):raise ValueError()
        return d
    except (ValueError,UnicodeDecodeError):raise ValidationError('Corps JSON invalide.')

@require_POST
def field_login(request):
    ip=request.META.get('REMOTE_ADDR','local');key='loginfail:'+ip
    if cache.get(key,0)>=10:return JsonResponse({'error':'Trop de tentatives ; réessayer dans cinq minutes.'},status=429)
    try:d=parse_json(request)
    except ValidationError:return JsonResponse({'error':'Requête invalide.'},status=400)
    user=authenticate(request,username=d.get('username',''),password=d.get('password',''))
    if not user or role(user) not in ('sales','manager','admin'):
        cache.set(key,cache.get(key,0)+1,300);return JsonResponse({'error':'Identifiants invalides ou rôle sans accès terrain.'},status=401)
    login(request,user);cache.delete(key);return JsonResponse({'ok':True})

@require_POST
def field_logout(request):
    from django.contrib.auth import logout
    logout(request);return JsonResponse({'ok':True})

@field_auth
@require_GET
def field_visits(request):
    visits=Visit.objects.filter(account__in=accounts_for(request.user),owner=request.user).select_related('account','site','contact').exclude(status='cancelled').order_by('scheduled_at')[:100]
    result=[{'id':v.pk,'account':v.account.name,'site':v.site.name,'objective':v.objective,'at':timezone.localtime(v.scheduled_at).strftime('%d/%m %H:%M'),'status':v.get_status_display(),'version':v.version,'report':v.report,'next_action':v.next_action,'contact':v.contact.name if v.contact else 'À confirmer','phone':v.contact.phone if v.contact else ''} for v in visits]
    return JsonResponse({'visits':result,'synced_at':timezone.now().isoformat()})

@field_auth
@require_POST
def field_report(request):
    d=parse_json(request)
    try:
        v=get_object_or_404(Visit,pk=int(d.get('visit',0)),owner=request.user,account__in=accounts_for(request.user))
        if len(str(d.get('report','')))>10000 or len(str(d.get('next_action','')))>240:raise ValueError()
        result=domain.submit_report(request.user,v,version=int(d.get('version',0)),report=d.get('report',''),next_action=d.get('next_action',''),next_due=date.fromisoformat(d.get('next_due','')),key=uuid.UUID(d.get('key','')))
    except (ValueError,TypeError):return JsonResponse({'error':'Données de compte rendu invalides.'},status=400)
    return JsonResponse(result)

@field_auth
@require_POST
def field_prospect(request):
    d=parse_json(request)
    try:key=uuid.UUID(d.get('key',''));name=d.get('name','').strip();action=d.get('next_action','').strip()
    except (ValueError,AttributeError):return JsonResponse({'error':'Référence invalide.'},status=400)
    if not name or len(name)>160 or not action or len(action)>240:return JsonResponse({'error':'Entreprise et prochaine action requises.'},status=400)
    digest=hashlib.sha256(json.dumps(d,sort_keys=True).encode()).hexdigest()
    try:
        with transaction.atomic():
            get_user_model().objects.select_for_update().get(pk=request.user.pk)
            old=SyncOperation.objects.filter(key=key).first()
            if old:
                if old.user_id!=request.user.pk or old.payload_hash!=digest:raise ValidationError('Référence de synchronisation déjà utilisée.')
                return JsonResponse(old.result)
            a=Account.objects.create(name=name,external_id='PRO-'+key.hex,segment='Prospect',owner=request.user,notes=action)
            Site.objects.create(account=a,name='Site à préciser')
            Opportunity.objects.create(account=a,title='Besoin terrain à qualifier',next_action=action)
            result={'id':a.pk,'status':'prospect synchronisé'};SyncOperation.objects.create(key=key,user=request.user,payload_hash=digest,result=result);domain.audit(request.user,a,'prospect.synced',a)
    except IntegrityError:return JsonResponse({'error':'Entreprise déjà connue. Rechercher et rapprocher le dossier ; brouillon conservé.'},status=409)
    return JsonResponse(result,status=201)
