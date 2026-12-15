from datetime import timedelta
from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import *
from .access import accounts_for,role

User=get_user_model()
class StyledForm(forms.Form): pass
class AccountForm(forms.ModelForm):
    class Meta:model=Account;fields=['name','external_id','segment','sector','potential','notes']
class ProductForm(forms.ModelForm):
    class Meta:model=Product;fields=['code','version','name','kind','category','monthly','currency','speed','active']
    def clean(self):
        d=super().clean()
        if d.get('kind')=='connection' and not d.get('speed'):raise ValidationError('Le débit est requis pour une connexion.')
        if d.get('kind')!='connection' and d.get('speed'):raise ValidationError('Le débit est réservé aux connexions.')
        return d
class DocumentForm(forms.ModelForm):
    class Meta:model=Document;fields=['title','file']
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        from django.conf import settings
        self.fields['file'].label=f'PDF ({settings.MAX_DOCUMENT_BYTES//1024//1024} Mo maximum)'
    def clean_file(self):
        f=self.cleaned_data['file']
        from django.conf import settings
        if f.size>settings.MAX_DOCUMENT_BYTES:raise ValidationError('Document trop volumineux pour cet hébergement.')
        header=f.read(5);f.seek(0)
        if header!=b'%PDF-':raise ValidationError('Un fichier PDF valide est requis.')
        return f
class SiteForm(forms.ModelForm):
    class Meta:model=Site;fields=['name','address','latitude','longitude','position_source','coverage']
    def clean(self):
        d=super().clean()
        if (d.get('latitude') is None)!=(d.get('longitude') is None):raise ValidationError('Renseigner les deux coordonnées ou aucune.')
        return d
class ContactForm(forms.ModelForm):
    class Meta:model=Contact;fields=['name','function','email','phone','decision_maker']
class OpportunityForm(forms.ModelForm):
    class Meta:model=Opportunity;fields=['title','stage','estimated_monthly','currency','probability','target_date','next_action','loss_reason'];widgets={'target_date':forms.DateInput(attrs={'type':'date'})}
    def clean(self):
        d=super().clean()
        if d.get('stage') in ('lost','paused') and not d.get('loss_reason'):raise ValidationError('Motif de clôture ou suspension requis.')
        return d
class ContractForm(forms.ModelForm):
    class Meta:model=Contract;fields=['reference','offer','parent','status','evidence','end_date','notice_days'];widgets={'end_date':forms.DateInput(attrs={'type':'date'})}
    def __init__(self,*args,account,**kwargs):
        super().__init__(*args,**kwargs);self.account=account
        self.fields['offer'].queryset=account.offers.filter(status='accepted');self.fields['parent'].queryset=account.contracts.filter(status='signed')
    def clean(self):
        d=super().clean()
        if d.get('status')=='signed' and not d.get('evidence','').strip():raise ValidationError('La signature doit être vérifiée avec une référence documentaire.')
        return d
class CUGForm(forms.ModelForm):
    class Meta:model=CUG;fields=['name','contract','minimum','count_basis','rule_source','tariff_effect']
    def __init__(self,*args,account,**kwargs):
        super().__init__(*args,**kwargs);self.fields['contract'].queryset=account.contracts.filter(status='signed')
class VisitForm(forms.ModelForm):
    class Meta:model=Visit;fields=['site','contact','technician','objective','scheduled_at','duration','status'];widgets={'scheduled_at':forms.DateTimeInput(attrs={'type':'datetime-local'})}
    def __init__(self,*args,account,user,**kwargs):
        super().__init__(*args,**kwargs);self.user=user
        self.fields['site'].queryset=account.sites.all();self.fields['contact'].queryset=account.contacts.all();self.fields['technician'].queryset=User.objects.filter(is_active=True,profile__role='tech')
    def clean(self):
        d=super().clean();start=d.get('scheduled_at');duration=d.get('duration')
        if start and duration:
            end=start+timedelta(minutes=duration)
            visits=Visit.objects.exclude(status__in=['cancelled','postponed']).filter(scheduled_at__lt=end,scheduled_at__gt=start-timedelta(hours=8))
            for v in visits:
                if v.scheduled_at+timedelta(minutes=v.duration)>start and (v.owner_id==self.user.pk or (d.get('technician') and v.technician_id==d['technician'].pk)):raise ValidationError('Chevauchement commercial ou ressource technique. Choisir un autre créneau.')
        return d
class TicketForm(forms.ModelForm):
    class Meta:model=Ticket;fields=['service','title','status','priority','due','notes'];widgets={'due':forms.DateInput(attrs={'type':'date'})}
    def __init__(self,*args,account,**kwargs):super().__init__(*args,**kwargs);self.fields['service'].queryset=account.services.all()
class CompetitionForm(forms.ModelForm):
    class Meta:model=Competition;fields=['competitor','product','observation','source','confidence','valid_until'];widgets={'valid_until':forms.DateInput(attrs={'type':'date'})}
class WorkOrderForm(forms.ModelForm):
    class Meta:model=WorkOrder;fields=['assigned_to','kind','status','scheduled_at','prerequisites','equipment','tests','reception'];widgets={'scheduled_at':forms.DateTimeInput(attrs={'type':'datetime-local'})}
    def __init__(self,*args,**kwargs):super().__init__(*args,**kwargs);self.fields['assigned_to'].queryset=User.objects.filter(is_active=True,profile__role='tech')
    def clean(self):
        d=super().clean()
        if d.get('status')=='done' and (not d.get('prerequisites') or not d.get('tests','').strip()):raise ValidationError('Prérequis et résultats des tests requis pour terminer.')
        return d
class FeasibilityForm(forms.ModelForm):
    class Meta:model=ChangeRequest;fields=['feasibility','technical_notes']
    def clean(self):
        d=super().clean()
        if d.get('feasibility')!='pending' and not d.get('technical_notes','').strip():raise ValidationError('Documenter l’étude technique et le mode de réalisation.')
        return d
class AlertForm(forms.ModelForm):
    class Meta:model=Alert;fields=['status','cause','confidence','next_action','due'];widgets={'due':forms.DateInput(attrs={'type':'date'})}
    def clean(self):
        d=super().clean()
        if not d.get('next_action') or not d.get('due'):raise ValidationError('Une action et une échéance sont requises.')
        return d
class QualityForm(forms.ModelForm):
    class Meta:model=QualityCheck;fields=['visit','contact','selection','independent_feedback','technical_trace','outcome','decision']
    def __init__(self,*args,account,**kwargs):
        super().__init__(*args,**kwargs);self.fields['visit'].queryset=account.visits.all();self.fields['contact'].queryset=account.contacts.filter(validated=True)
    def clean(self):
        d=super().clean()
        if d.get('outcome')!='pending' and not d.get('independent_feedback','').strip():raise ValidationError('Tracer le retour indépendant ou les tentatives non concluantes.')
        return d
class ChangeForm(forms.Form):
    kind=forms.ChoiceField(label='Parcours',choices=ChangeRequest.KINDS)
    site=forms.ModelChoiceField(label='Site',queryset=Site.objects.none())
    contract=forms.ModelChoiceField(label='Contrat / avenant signé',queryset=Contract.objects.none())
    cug=forms.ModelChoiceField(label='CUG existant',queryset=CUG.objects.none(),required=False)
    product=forms.ModelChoiceField(label='Produit B2B / première catégorie',queryset=Product.objects.filter(active=True))
    quantity=forms.IntegerField(label='Quantité',min_value=1,max_value=100,initial=1)
    product2=forms.ModelChoiceField(label='Deuxième catégorie (facultatif)',queryset=Product.objects.filter(active=True,kind='mobile'),required=False)
    quantity2=forms.IntegerField(label='Quantité deuxième catégorie',min_value=1,max_value=100,required=False)
    targets=forms.ModelMultipleChoiceField(label='Services à modifier (débit / forfait / option)',queryset=Service.objects.none(),required=False)
    reason=forms.CharField(label='Besoin / justification',widget=forms.Textarea)
    desired_date=forms.DateField(label='Date souhaitée (ne vaut pas confirmation)',required=False,widget=forms.DateInput(attrs={'type':'date'}))
    key=forms.UUIDField(widget=forms.HiddenInput,initial=uuid.uuid4)
    def __init__(self,*args,account,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['site'].queryset=account.sites.all();self.fields['contract'].queryset=account.contracts.filter(status='signed');self.fields['cug'].queryset=account.cugs.all();self.fields['targets'].queryset=account.services.filter(state='active')
    def clean(self):
        d=super().clean()
        if bool(d.get('product2'))!=bool(d.get('quantity2')):raise ValidationError('Deuxième produit et quantité vont ensemble.')
        if d.get('kind') in ('upgrade','migrate'):
            if not d.get('targets') or d.get('product2') or d.get('quantity')!=1:raise ValidationError('Sélectionner les services cibles ; quantité 1 par cible, sans deuxième catégorie.')
        elif d.get('targets'):raise ValidationError('Une création ne modifie pas de service existant.')
        return d
class ConfirmForm(forms.Form):
    reference=forms.CharField(label='Référence opérateur',max_length=160)
    source=forms.CharField(label='Système / source de confirmation',max_length=160)
    evidence=forms.CharField(label='Preuve consultable : référence documentaire, résultat et emplacement',widget=forms.Textarea)
    technical_at=forms.DateTimeField(label='Date technique confirmée',widget=forms.DateTimeInput(attrs={'type':'datetime-local'}))
    billing_date=forms.DateField(label='Date d’effet financière (laisser vide si inconnue)',required=False,widget=forms.DateInput(attrs={'type':'date'}))
    billing_source=forms.CharField(label='Source de la date financière',max_length=200,required=False)
    equipment=forms.CharField(label='Équipement affecté / remplacé',max_length=160,required=False)
class OfferForm(forms.Form):
    opportunity=forms.ModelChoiceField(label='Opportunité',queryset=Opportunity.objects.none(),required=False)
    product=forms.ModelChoiceField(label='Produit / catégorie 1',queryset=Product.objects.filter(active=True))
    quantity=forms.IntegerField(label='Quantité',min_value=1,max_value=100,initial=1)
    product2=forms.ModelChoiceField(label='Produit / catégorie 2',queryset=Product.objects.filter(active=True),required=False)
    quantity2=forms.IntegerField(label='Quantité catégorie 2',min_value=1,max_value=100,required=False)
    valid_until=forms.DateField(label='Valable jusqu’au',widget=forms.DateInput(attrs={'type':'date'}))
    terms=forms.CharField(label='Conditions / durée / frais initiaux / validations',widget=forms.Textarea)
    def __init__(self,*args,account,**kwargs):super().__init__(*args,**kwargs);self.fields['opportunity'].queryset=account.opportunities.all()
    def clean(self):
        d=super().clean()
        if bool(d.get('product2'))!=bool(d.get('quantity2')):raise ValidationError('Deuxième produit et quantité vont ensemble.')
        if d.get('product2') and d.get('product') and d['product2'].currency!=d['product'].currency:raise ValidationError('Utiliser une seule devise par offre.')
        return d
