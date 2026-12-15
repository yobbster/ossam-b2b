import uuid
import unicodedata
from django.core.validators import FileExtensionValidator
from decimal import Decimal
from django.db import models
from django.db.models import Q
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

User = settings.AUTH_USER_MODEL

class Stamp(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class Profile(models.Model):
    ROLES = [('admin','Administration'),('manager','Responsable commercial'),('sales','Commercial'),('adv','Administration des ventes'),('tech','Technique'),('quality','Qualité indépendante'),('analyst','Analyse revenu'),('support','Service client')]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=16, choices=ROLES, default='sales')

class Account(Stamp):
    name = models.CharField('Entreprise', max_length=160)
    normalized_name = models.CharField(max_length=180, unique=True, editable=False)
    external_id = models.CharField('Référence entreprise', max_length=80, unique=True)
    segment = models.CharField('Segment', max_length=24, choices=[('PME','PME'),('Grand compte','Grand compte'),('Prospect','Prospect')], default='PME')
    sector = models.CharField('Secteur', max_length=100, blank=True)
    owner = models.ForeignKey(User, on_delete=models.PROTECT, related_name='accounts')
    potential = models.DecimalField('Potentiel mensuel estimé', max_digits=12, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    notes = models.TextField('Notes', blank=True)
    version = models.PositiveIntegerField(default=1)
    def save(self, *args, **kwargs):
        self.normalized_name = ''.join(c for c in unicodedata.normalize('NFKD', self.name.casefold()) if not unicodedata.combining(c)).strip()
        super().save(*args, **kwargs)
    def __str__(self): return self.name

class Site(Stamp):
    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='sites')
    name = models.CharField('Nom du site', max_length=120)
    address = models.CharField('Adresse', max_length=240, blank=True)
    latitude = models.DecimalField('Latitude', max_digits=9, decimal_places=6, null=True, blank=True, validators=[MinValueValidator(-90),MaxValueValidator(90)])
    longitude = models.DecimalField('Longitude', max_digits=9, decimal_places=6, null=True, blank=True, validators=[MinValueValidator(-180),MaxValueValidator(180)])
    position_source = models.CharField('Source / fiabilité', max_length=160, default='À confirmer')
    coverage = models.CharField('Couverture technique', max_length=30, choices=[('unknown','À vérifier'),('eligible','Éligible'),('study','Étude nécessaire'),('unavailable','Indisponible')], default='unknown')
    class Meta:
        constraints = [models.UniqueConstraint(fields=['account','name'], name='unique_account_site'),models.CheckConstraint(condition=(Q(latitude__isnull=True,longitude__isnull=True)|Q(latitude__isnull=False,longitude__isnull=False)),name='coordinates_pair')]
    def __str__(self): return f'{self.account.name} / {self.name}'

class Contact(Stamp):
    account = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='contacts')
    name = models.CharField('Nom',max_length=120)
    function = models.CharField('Fonction',max_length=100,blank=True)
    email = models.EmailField('Courriel',blank=True)
    phone = models.CharField('Téléphone',max_length=60,blank=True)
    decision_maker = models.BooleanField('Décideur confirmé',default=False)
    validated = models.BooleanField('Contact validé pour vérification',default=False)
    def __str__(self): return self.name

class Product(Stamp):
    KINDS = [('mobile','Ligne mobile B2B'),('connection','Connexion entreprise'),('option','Option B2B')]
    code = models.CharField(max_length=40)
    version = models.PositiveIntegerField(default=1)
    name = models.CharField('Produit',max_length=120)
    kind = models.CharField('Type',max_length=20,choices=KINDS)
    category = models.CharField('Catégorie',max_length=60,blank=True)
    monthly = models.DecimalField('Récurrent mensuel',max_digits=12,decimal_places=2,validators=[MinValueValidator(0)])
    currency = models.CharField('Devise / unité',max_length=8,default='UT')
    speed = models.PositiveIntegerField('Débit Mbit/s',null=True,blank=True)
    active = models.BooleanField(default=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=['code','version'],name='unique_product_version')]
    def __str__(self): return f'{self.name} · v{self.version}'

class Opportunity(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='opportunities')
    title=models.CharField('Opportunité',max_length=160)
    stage=models.CharField('Stade',max_length=24,choices=[('qualification','Qualification'),('study','Étude'),('offer','Offre'),('negotiation','Négociation'),('won','Gagnée'),('lost','Perdue'),('paused','Suspendue')],default='qualification')
    estimated_monthly=models.DecimalField('Récurrent estimé',max_digits=12,decimal_places=2,validators=[MinValueValidator(0)],default=0)
    currency=models.CharField('Devise / unité',max_length=8,default='UT')
    probability=models.PositiveSmallIntegerField('Probabilité %',default=30,validators=[MaxValueValidator(100)])
    target_date=models.DateField('Échéance',null=True,blank=True)
    next_action=models.CharField('Prochaine action',max_length=240)
    loss_reason=models.TextField('Motif de perte / suspension',blank=True)

class Offer(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='offers')
    opportunity=models.ForeignKey(Opportunity,on_delete=models.PROTECT,null=True,blank=True)
    reference=models.CharField(max_length=80)
    version=models.PositiveIntegerField(default=1)
    status=models.CharField(max_length=20,choices=[('draft','Brouillon'),('sent','Envoyée'),('accepted','Acceptée')],default='draft')
    terms=models.TextField('Conditions',blank=True)
    currency=models.CharField(max_length=8,default='UT')
    valid_until=models.DateField('Valable jusqu’au',null=True,blank=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=['reference','version'],name='unique_offer_version')]

class OfferLine(models.Model):
    offer=models.ForeignKey(Offer,on_delete=models.CASCADE,related_name='lines')
    product=models.ForeignKey(Product,on_delete=models.PROTECT)
    quantity=models.PositiveIntegerField(default=1,validators=[MinValueValidator(1)])
    snapshot=models.JSONField(default=dict)

class Contract(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='contracts')
    reference=models.CharField('Référence',max_length=80,unique=True)
    offer=models.ForeignKey(Offer,on_delete=models.PROTECT,null=True,blank=True)
    parent=models.ForeignKey('self',on_delete=models.PROTECT,null=True,blank=True,related_name='amendments')
    status=models.CharField('Statut',max_length=16,choices=[('draft','Brouillon'),('signed','Signé et vérifié'),('expired','Expiré')],default='draft')
    evidence=models.TextField('Référence documentaire et validation humaine',blank=True)
    end_date=models.DateField('Échéance',null=True,blank=True)
    notice_days=models.PositiveIntegerField('Préavis (jours)',default=30)
    checked_by=models.ForeignKey(User,on_delete=models.PROTECT,null=True,blank=True)

class CUG(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='cugs')
    contract=models.ForeignKey(Contract,on_delete=models.PROTECT)
    name=models.CharField('Groupe CUG',max_length=100)
    minimum=models.PositiveIntegerField('Seuil minimum',default=10)
    count_basis=models.CharField('Base de comptage',max_length=20,choices=[('active','Lignes actives confirmées'),('ordered','Lignes commandées'),('eligible','Lignes éligibles')],default='active')
    rule_source=models.CharField('Source / validation de la règle',max_length=240,default='Hypothèse de démonstration à confirmer')
    tariff_effect=models.CharField('Règle de date d’effet tarifaire',max_length=240,default='À confirmer avec le BSS')
    class Meta:
        constraints=[models.UniqueConstraint(fields=['account','name'],name='unique_account_cug')]

class Service(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='services')
    site=models.ForeignKey(Site,on_delete=models.PROTECT,related_name='services')
    contract=models.ForeignKey(Contract,on_delete=models.PROTECT)
    cug=models.ForeignKey(CUG,on_delete=models.PROTECT,null=True,blank=True,related_name='services')
    reference=models.CharField(max_length=100,unique=True)
    kind=models.CharField(max_length=20,choices=Product.KINDS)
    category=models.CharField(max_length=60,blank=True)
    state=models.CharField(max_length=20,default='active')
    product_snapshot=models.JSONField(default=dict)
    speed=models.PositiveIntegerField(null=True,blank=True)
    monthly=models.DecimalField(max_digits=12,decimal_places=2)
    currency=models.CharField(max_length=8,default='UT')
    equipment=models.CharField(max_length=160,blank=True)
    version=models.PositiveIntegerField(default=1)
    technical_at=models.DateTimeField()
    billing_date=models.DateField(null=True,blank=True)
    source=models.CharField(max_length=160)

class ChangeRequest(Stamp):
    KINDS=[('new_cug','Nouveau client / CUG'),('add_lines','Ajout de lignes'),('connection','Nouvelle connexion'),('upgrade','Augmentation de débit'),('migrate','Forfait / option B2B')]
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='changes')
    site=models.ForeignKey(Site,on_delete=models.PROTECT)
    contract=models.ForeignKey(Contract,on_delete=models.PROTECT)
    cug=models.ForeignKey(CUG,on_delete=models.PROTECT,null=True,blank=True)
    kind=models.CharField(max_length=20,choices=KINDS)
    key=models.UUIDField(default=uuid.uuid4,unique=True)
    request_hash=models.CharField(max_length=64,default='',editable=False)
    status=models.CharField(max_length=20,default='draft',choices=[('draft','À valider'),('approved','Acceptée'),('partial','Partielle'),('applied','Appliquée')])
    requested_by=models.ForeignKey(User,on_delete=models.PROTECT,related_name='requested_changes')
    approved_by=models.ForeignKey(User,on_delete=models.PROTECT,null=True,blank=True,related_name='approved_changes')
    desired_date=models.DateField('Date souhaitée',null=True,blank=True)
    reason=models.TextField('Besoin / motif')
    feasibility=models.CharField('Faisabilité',max_length=16,choices=[('pending','À étudier'),('remote','À distance confirmée'),('onsite','Intervention nécessaire')],default='pending')
    technical_notes=models.TextField('Étude / décision technique',blank=True)
    baseline=models.JSONField(default=dict)

class OrderItem(Stamp):
    change=models.ForeignKey(ChangeRequest,on_delete=models.CASCADE,related_name='items')
    key=models.UUIDField(default=uuid.uuid4,unique=True)
    target=models.ForeignKey(Service,on_delete=models.PROTECT,null=True,blank=True,related_name='change_items')
    expected_version=models.PositiveIntegerField(null=True,blank=True)
    proposed=models.JSONField()
    result=models.CharField(max_length=16,choices=[('pending','En attente'),('failed','Échoué'),('confirmed','Confirmé')],default='pending')
    failure=models.CharField(max_length=240,blank=True)
    service=models.ForeignKey(Service,on_delete=models.PROTECT,null=True,blank=True,related_name='origin_items')

class Confirmation(Stamp):
    item=models.OneToOneField(OrderItem,on_delete=models.PROTECT,related_name='confirmation')
    source=models.CharField(max_length=160)
    reference=models.CharField(max_length=160)
    evidence=models.TextField()
    technical_at=models.DateTimeField()
    billing_date=models.DateField(null=True,blank=True)
    billing_source=models.CharField(max_length=200,blank=True)
    recorded_by=models.ForeignKey(User,on_delete=models.PROTECT)

class ServiceRevision(models.Model):
    service=models.ForeignKey(Service,on_delete=models.PROTECT,related_name='revisions')
    confirmation=models.OneToOneField(Confirmation,on_delete=models.PROTECT)
    before=models.JSONField()
    after=models.JSONField()
    created_at=models.DateTimeField(auto_now_add=True)

class WorkOrder(Stamp):
    change=models.ForeignKey(ChangeRequest,on_delete=models.CASCADE,related_name='work_orders')
    assigned_to=models.ForeignKey(User,on_delete=models.PROTECT,related_name='work_orders')
    kind=models.CharField('Type',max_length=30,choices=[('survey','Repérage'),('install','Installation'),('upgrade','Modification')],default='survey')
    status=models.CharField('État',max_length=20,choices=[('planned','Planifiée'),('blocked','Bloquée'),('partial','Partielle'),('done','Terminée')],default='planned')
    scheduled_at=models.DateTimeField('Créneau',null=True,blank=True)
    prerequisites=models.BooleanField('Accès et prérequis validés',default=False)
    equipment=models.CharField('Matériel utilisé / manquant',max_length=240,blank=True)
    tests=models.TextField('Tests / résultats / reste à faire',blank=True)
    reception=models.CharField('Réception client',max_length=16,choices=[('pending','En attente'),('accepted','Acceptée'),('disputed','Contestée')],default='pending')

class Visit(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='visits')
    site=models.ForeignKey(Site,on_delete=models.PROTECT)
    owner=models.ForeignKey(User,on_delete=models.PROTECT,related_name='visits')
    technician=models.ForeignKey(User,on_delete=models.PROTECT,related_name='joint_visits',null=True,blank=True)
    contact=models.ForeignKey(Contact,on_delete=models.PROTECT,null=True,blank=True)
    objective=models.CharField('Objectif',max_length=240)
    scheduled_at=models.DateTimeField('Date et heure')
    duration=models.PositiveIntegerField('Durée (minutes)',default=60,validators=[MinValueValidator(5),MaxValueValidator(480)])
    status=models.CharField('État',max_length=20,choices=[('proposed','Proposée'),('confirmed','Confirmée'),('done','Réalisée'),('postponed','Reportée'),('absent','Client absent'),('cancelled','Annulée')],default='proposed')
    report=models.TextField('Résultat / compte rendu',blank=True)
    next_action=models.CharField('Prochaine action',max_length=240,blank=True)
    next_due=models.DateField('Échéance de la prochaine action',null=True,blank=True)
    version=models.PositiveIntegerField(default=1)

class SyncOperation(models.Model):
    key=models.UUIDField(unique=True)
    user=models.ForeignKey(User,on_delete=models.PROTECT)
    payload_hash=models.CharField(max_length=64)
    result=models.JSONField()
    created_at=models.DateTimeField(auto_now_add=True)

class Ticket(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='tickets')
    service=models.ForeignKey(Service,on_delete=models.PROTECT,null=True,blank=True)
    title=models.CharField('Incident',max_length=160)
    status=models.CharField('État',max_length=20,choices=[('open','Ouvert'),('progress','En traitement'),('closed','Résolu')],default='open')
    priority=models.CharField('Priorité',max_length=16,choices=[('normal','Normale'),('high','Haute')],default='normal')
    owner=models.ForeignKey(User,on_delete=models.PROTECT)
    due=models.DateField('Échéance')
    notes=models.TextField('Diagnostic / suite',blank=True)

class Revenue(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='revenues')
    period=models.DateField()
    product=models.CharField(max_length=80)
    amount=models.DecimalField(max_digits=14,decimal_places=2)
    usage=models.DecimalField(max_digits=14,decimal_places=2,null=True,blank=True)
    usage_unit=models.CharField(max_length=20,blank=True)
    currency=models.CharField(max_length=8)
    source=models.CharField(max_length=160)
    class Meta:
        constraints=[models.UniqueConstraint(fields=['account','period','product','currency','source'],name='unique_revenue_period')]

class ImportBatch(models.Model):
    digest=models.CharField(max_length=64,unique=True)
    user=models.ForeignKey(User,on_delete=models.PROTECT)
    rows=models.PositiveIntegerField()
    created_at=models.DateTimeField(auto_now_add=True)

class Alert(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='alerts')
    key=models.CharField(max_length=160,unique=True)
    kind=models.CharField(max_length=20,default='revenue')
    title=models.CharField(max_length=200)
    details=models.TextField()
    status=models.CharField('État',max_length=16,choices=[('open','À instruire'),('progress','En analyse'),('closed','Traitée')],default='open')
    cause=models.CharField('Cause',max_length=100,blank=True)
    confidence=models.CharField('Niveau de confirmation',max_length=16,choices=[('unknown','Inconnue'),('probable','Probable'),('confirmed','Confirmée')],default='unknown')
    next_action=models.CharField('Prochaine action',max_length=240,blank=True)
    due=models.DateField('Échéance',null=True,blank=True)
    owner=models.ForeignKey(User,on_delete=models.PROTECT)

class QualityCheck(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='checks')
    visit=models.ForeignKey(Visit,on_delete=models.PROTECT,null=True,blank=True)
    contact=models.ForeignKey(Contact,on_delete=models.PROTECT)
    reviewer=models.ForeignKey(User,on_delete=models.PROTECT)
    selection=models.CharField('Sélection',max_length=100,default='Par risque')
    declaration=models.TextField('Déclaration originale figée')
    independent_feedback=models.TextField('Retour indépendant / tentatives',blank=True)
    technical_trace=models.TextField('Trace technique et source',blank=True)
    outcome=models.CharField('Issue',max_length=20,choices=[('pending','À vérifier'),('corroborated','Corroboré'),('contradicted','Contredit'),('inconclusive','Non concluant')],default='pending')
    reply=models.TextField('Droit de réponse commercial',blank=True)
    decision=models.TextField('Décision / action corrective',blank=True)

class Competition(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='competition')
    competitor=models.CharField('Concurrent déclaré',max_length=100)
    product=models.CharField('Produit / offre',max_length=100)
    observation=models.TextField('Observation')
    source=models.CharField('Source',max_length=200)
    confidence=models.CharField('Niveau de confirmation',max_length=16,choices=[('declared','Déclaratif'),('confirmed','Confirmé')],default='declared')
    valid_until=models.DateField('Valable jusqu’au',null=True,blank=True)

class Audit(models.Model):
    actor=models.ForeignKey(User,on_delete=models.PROTECT,null=True)
    account=models.ForeignKey(Account,on_delete=models.PROTECT,null=True)
    action=models.CharField(max_length=80)
    entity=models.CharField(max_length=120)
    before=models.JSONField(default=dict)
    after=models.JSONField(default=dict)
    created_at=models.DateTimeField(auto_now_add=True)

def document_path(instance,filename):return 'private/'+uuid.uuid4().hex+'.pdf'

class Document(Stamp):
    account=models.ForeignKey(Account,on_delete=models.CASCADE,related_name='documents')
    title=models.CharField('Document / référence',max_length=160)
    file=models.FileField('PDF (10 Mo maximum)',upload_to=document_path,validators=[FileExtensionValidator(['pdf'])])
    digest=models.CharField(max_length=64)
    uploaded_by=models.ForeignKey(User,on_delete=models.PROTECT)

class PrivateFile(models.Model):
    """Bounded private MVP documents, durable across serverless invocations."""
    name=models.CharField(max_length=240,unique=True)
    content=models.BinaryField()
    created_at=models.DateTimeField(auto_now_add=True)
