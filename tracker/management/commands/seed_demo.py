import secrets
from datetime import timedelta,date
from decimal import Decimal
from pathlib import Path
from django.core.management.base import BaseCommand,CommandError
from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone
from tracker.models import *
from tracker import services as s

class Command(BaseCommand):
    help='Create clearly fictional demo data, once. Never overwrites real records.'
    def add_arguments(self,parser):
        parser.add_argument('--credentials-file',default=None,help='Private local output file for generated demo credentials')
    @transaction.atomic
    def handle(self,*args,**options):
        if not settings.DEMO_MODE:raise CommandError('Enable DEMO_MODE explicitly to seed fictional data.')
        if Account.objects.exists() or get_user_model().objects.exists():raise CommandError('Database is not empty. Demo seed refuses to overwrite existing data.')
        password=secrets.token_urlsafe(15)
        users={}
        for username,name,r in [('admin','Alex · Administration','admin'),('commercial','Camille · Commercial','sales'),('adv','Morgan · ADV','adv'),('tech','Sam · Technique','tech'),('qualite','Lou · Qualité','quality'),('analyste','Robin · Revenu','analyst'),('responsable','Noa · Responsable','manager'),('support','Charlie · Support','support')]:
            u=get_user_model().objects.create_user(username,first_name=name,password=password,is_superuser=r=='admin');Profile.objects.create(user=u,role=r);users[r]=u
        mobile=Product.objects.create(code='MOB-EMP',name='Mobile B2B · Employés',kind='mobile',category='Employés',monthly=10)
        manager=Product.objects.create(code='MOB-ENC',name='Mobile B2B · Encadrement',kind='mobile',category='Encadrement',monthly=20)
        internet=Product.objects.create(code='NET-20',name='Connexion entreprise · 20',kind='connection',monthly=100,speed=20)
        fast=Product.objects.create(code='NET-100',name='Connexion entreprise · 100',kind='connection',monthly=250,speed=100)
        Product.objects.create(code='OPT-B2B',name='Option B2B · Encadrement',kind='option',category='Encadrement',monthly=2)
        now=timezone.now();today=timezone.localdate()
        a=Account.objects.create(name='PME Atlas',external_id='DEMO-ATLAS',owner=users['sales'],sector='Services aux entreprises',potential=600,notes='FICTIF — compte de démonstration des parcours CUG, connexion et évolution de débit.')
        hq=Site.objects.create(account=a,name='Siège',address='Emplacement fictif de démonstration',latitude='-11.660000',longitude='27.480000',coverage='eligible',position_source='FICTIF · coordonnées illustratives')
        south=Site.objects.create(account=a,name='Agence Sud',address='Emplacement fictif de démonstration',latitude='-11.701000',longitude='27.502000',coverage='study',position_source='FICTIF · coordonnées illustratives')
        contact=Contact.objects.create(account=a,name='Contact Atlas (fictif)',function='Direction administrative',email='contact@example.invalid',decision_maker=True,validated=True)
        offer=Offer.objects.create(account=a,reference='OFF-DEMO-ATLAS',status='accepted',currency='UT',valid_until=today+timedelta(days=30),terms='FICTIF · minimum de test 10 lignes actives, catégories Employés / Encadrement. Tarifs de démonstration, pas une offre opérateur réelle.')
        for p,q in [(mobile,8),(manager,4)]:OfferLine.objects.create(offer=offer,product=p,quantity=q,snapshot=s.snapshot(p))
        contract=Contract.objects.create(account=a,reference='CT-DEMO-ATLAS',offer=offer,status='signed',evidence='FICTIF — accord et contrôle humain simulés pour démonstration',checked_by=users['adv'],end_date=today+timedelta(days=65))
        group=CUG.objects.create(account=a,contract=contract,name='CUG-ATLAS-01',minimum=10,rule_source='FICTIF — seuil actif de test, à confirmer avec le client')
        first=s.create_change(users['sales'],account=a,site=hq,contract=contract,cug=group,kind='new_cug',reason='FICTIF — 12 lignes employés, deux catégories',key=uuid.uuid4(),selections=[{'product':mobile,'quantity':8},{'product':manager,'quantity':4}]);s.approve_change(users['adv'],first)
        for item in first.items.all():s.confirm_item(users['adv'],item,source='FICTIF · opérateur de test',reference='DEMO-ACT-'+str(item.pk),evidence='FICTIF — confirmation technique de test, aucun abonnement réel',technical_at=now-timedelta(days=8))
        add=s.create_change(users['sales'],account=a,site=hq,contract=contract,cug=group,kind='add_lines',reason='FICTIF — ajout de trois lignes au même CUG',key=uuid.uuid4(),selections=[{'product':mobile,'quantity':3}]);s.approve_change(users['adv'],add)
        for item in list(add.items.all())[:2]:s.confirm_item(users['adv'],item,source='FICTIF · opérateur de test',reference='DEMO-ADD-'+str(item.pk),evidence='FICTIF — ajout partiel au parc',technical_at=now-timedelta(days=2))
        s.fail_item(users['adv'],add.items.last(),'FICTIF — pièce de souscription manquante ; ADV relance le contact client.')
        connect=s.create_change(users['sales'],account=a,site=south,contract=contract,kind='connection',reason='FICTIF — connexion Agence Sud avec routeur',key=uuid.uuid4(),selections=[{'product':internet,'quantity':1}],feasibility='onsite',technical_notes='FICTIF — étude valide, routeur RTR-DEMO-01 requis')
        WorkOrder.objects.create(change=connect,assigned_to=users['tech'],kind='install',status='done',prerequisites=True,equipment='RTR-DEMO-01',tests='FICTIF — tests de connectivité concluants',reception='accepted',scheduled_at=now-timedelta(days=2));s.approve_change(users['adv'],connect)
        svc=s.confirm_item(users['adv'],connect.items.first(),source='FICTIF · exploitation',reference='DEMO-NET-20',evidence='FICTIF — procès-verbal technique de test',technical_at=now-timedelta(days=1),equipment='RTR-DEMO-01')
        upgrade=s.create_change(users['sales'],account=a,site=south,contract=contract,kind='upgrade',reason='FICTIF — demande d’évolution 20 vers 100 Mbit/s, parc toujours à 20',key=uuid.uuid4(),selections=[{'product':fast,'quantity':1,'target':svc}],feasibility='remote',technical_notes='FICTIF — évolution distante techniquement possible, pas de déplacement requis');s.approve_change(users['adv'],upgrade)
        examples=[('Groupe Horizon','DEMO-HORIZON','Grand compte','Logistique',-11.632,27.468,'study'),('Clinique des Jardins','DEMO-CLINIQUE','PME','Santé',-11.651,27.509,'eligible'),('Atelier Kivu','DEMO-KIVU','Prospect','Industrie',-11.689,27.456,'unknown'),('Maison Nuru','DEMO-NURU','PME','Commerce',None,None,'unknown')]
        accounts=[a]
        for name,ref,segment,sector,lat,lon,coverage in examples:
            acc=Account.objects.create(name=name,external_id=ref,segment=segment,sector=sector,owner=users['sales'],potential=350,notes='FICTIF — entreprise de démonstration');accounts.append(acc)
            Site.objects.create(account=acc,name='Site principal',latitude=lat,longitude=lon,coverage=coverage,position_source='FICTIF · position illustrative' if lat else 'Position à confirmer')
            Opportunity.objects.create(account=acc,title='Développer la solution entreprise',stage='study' if segment=='Grand compte' else 'qualification',estimated_monthly=220,probability=40,target_date=today+timedelta(days=14),next_action='FICTIF — qualifier les usages et le décideur')
        Opportunity.objects.create(account=a,title='Évolution de capacité Agence Sud',stage='offer',estimated_monthly=150,probability=70,target_date=today+timedelta(days=7),next_action='FICTIF — confirmer la date de bascule distante')
        first_visit=None
        for i,acc in enumerate(accounts[:4]):
            v=Visit.objects.create(account=acc,site=acc.sites.first(),owner=users['sales'],contact=contact if acc==a else None,objective=['Revue du parc et ajout de lignes','Repérage du site et besoins multisites','Qualification des usages professionnels','Premier échange et identification du décideur'][i],scheduled_at=timezone.localtime().replace(hour=9+i*2,minute=0,second=0,microsecond=0),technician=users['tech'] if i==1 else None,status='confirmed',duration=60)
            if i==0:first_visit=v
        first_visit.report='FICTIF — client intéressé par un débit supérieur, date à confirmer.';first_visit.save()
        QualityCheck.objects.create(account=a,visit=first_visit,contact=contact,reviewer=users['quality'],declaration=first_visit.report,independent_feedback='FICTIF — le contact confirme le besoin mais attend un planning technique.',technical_trace='FICTIF — demande 100 Mbit/s en attente, parc confirmé 20.',outcome='corroborated',decision='FICTIF — transmettre une proposition de date à confirmer.')
        Ticket.objects.create(account=a,service=svc,title='FICTIF — lenteur intermittente à investiguer',owner=users['support'],due=today+timedelta(days=2),notes='FICTIF — diagnostic ouvert, aucun incident réseau réel connu.')
        prior=(today.replace(day=1)-timedelta(days=1)).replace(day=1);current=today.replace(day=1)
        Revenue.objects.create(account=a,period=prior,product='Mobile B2B',amount=200,currency='UT',source='FICTIF · relevé exemple',usage=1000,usage_unit='minutes')
        Revenue.objects.create(account=a,period=current,product='Mobile B2B',amount=140,currency='UT',source='FICTIF · relevé exemple',usage=650,usage_unit='minutes');s.detect_drops({a.pk})
        Competition.objects.create(account=accounts[1],competitor='Opérateur concurrent fictif',product='Connexion entreprise',observation='FICTIF — prix évoqué en entretien, non corroboré',source='FICTIF · compte rendu de discussion',valid_until=today+timedelta(days=30))
        path=Path(options['credentials_file']) if options['credentials_file'] else settings.BASE_DIR/'work/local/ACCES_DEMO.txt';path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text('ACCÈS DE DÉMONSTRATION — NE PAS PARTAGER EN PRODUCTION\n\nCentral : '+settings.CENTRAL_APP_URL+'\nTerrain : '+settings.FIELD_APP_URL+'\n\nIdentifiants : admin, commercial, adv, tech, qualite, analyste, responsable, support\nMot de passe commun initial : '+password+'\n\nCes comptes et données sont fictifs. Changez les mots de passe avant toute utilisation réelle.\n',encoding='utf-8')
        self.stdout.write('Fictional demo created. Generated credentials saved only to the requested private local file.')
