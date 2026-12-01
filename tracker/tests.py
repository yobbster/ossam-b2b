import uuid,json
from concurrent.futures import ThreadPoolExecutor
from datetime import date,timedelta
from decimal import Decimal
from django.test import TestCase,TransactionTestCase,Client
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError,PermissionDenied
from django.db import connection,close_old_connections
from django.utils import timezone
from .models import *
from . import services as s
from .forms import VisitForm,WorkOrderForm,ChangeForm

class ScenarioMixin:
    def make_data(self):
        User=get_user_model();self.sales=User.objects.create_user('sales',password='Test-password-123');Profile.objects.create(user=self.sales,role='sales')
        self.adv=User.objects.create_user('adv');Profile.objects.create(user=self.adv,role='adv')
        self.tech=User.objects.create_user('tech');Profile.objects.create(user=self.tech,role='tech')
        self.quality=User.objects.create_user('quality');Profile.objects.create(user=self.quality,role='quality')
        self.analyst=User.objects.create_user('analyst');Profile.objects.create(user=self.analyst,role='analyst')
        self.other=User.objects.create_user('other');Profile.objects.create(user=self.other,role='sales')
        self.admin=User.objects.create_user('admin',is_superuser=True)
        self.a=Account.objects.create(name='Example Ltd',external_id='A01',owner=self.sales)
        self.site=Site.objects.create(account=self.a,name='HQ',latitude='-11.660000',longitude='27.480000')
        self.contract=Contract.objects.create(account=self.a,reference='CT-01',status='signed',evidence='Test signed reference')
        self.group=CUG.objects.create(account=self.a,contract=self.contract,name='Group',minimum=10)
        self.mobile=Product.objects.create(code='MOB',name='Mobile',kind='mobile',category='Employés',monthly=10)
        self.enc=Product.objects.create(code='ENC',name='Manager',kind='mobile',category='Encadrement',monthly=20)
        self.net=Product.objects.create(code='N20',name='Internet20',kind='connection',monthly=100,speed=20)
        self.fast=Product.objects.create(code='N100',name='Internet100',kind='connection',monthly=250,speed=100)
        self.now=timezone.now()-timedelta(minutes=1)
    def change(self,kind='new_cug',selections=None,**kwargs):
        return s.create_change(self.sales,account=self.a,site=self.site,contract=self.contract,cug=self.group if kind in ['new_cug','add_lines'] else None,kind=kind,key=uuid.uuid4(),selections=selections or [{'product':self.mobile,'quantity':12}],reason='Test business request',**kwargs)
    def confirm(self,item,**kwargs):
        return s.confirm_item(self.adv,item,reference='REF-'+str(item.pk),source='TEST source',evidence='TEST proof reference',technical_at=self.now,**kwargs)
    def active_mobile(self):
        c=self.change();s.approve_change(self.adv,c)
        for item in c.items.all():self.confirm(item)
        return c
    def active_net(self):
        c=self.change('connection',[{'product':self.net,'quantity':1}],feasibility='remote',technical_notes='Remote execution confirmed');s.approve_change(self.adv,c);return self.confirm(c.items.first())

class BusinessTests(ScenarioMixin,TestCase):
    def setUp(self):self.make_data()
    def test_sc13_partial_batch_retry_no_duplicates(self):
        c=self.change(selections=[{'product':self.mobile,'quantity':8},{'product':self.enc,'quantity':4}]);s.approve_change(self.adv,c)
        items=list(c.items.all())
        for item in items[:10]:self.confirm(item)
        for item in items[10:]:s.fail_item(self.adv,item,'Test failure; retry remaining')
        c.refresh_from_db();self.assertEqual(c.status,'partial');self.assertEqual(self.a.services.count(),10)
        self.confirm(items[0]);self.assertEqual(self.a.services.count(),10)
        for item in items[10:]:self.confirm(item)
        c.refresh_from_db();self.assertEqual(c.status,'applied');self.assertEqual(self.a.services.count(),12);self.assertEqual(Confirmation.objects.count(),12)
    def test_partial_under_threshold_creates_exception(self):
        c=self.change();s.approve_change(self.adv,c)
        for item in list(c.items.all())[:9]:self.confirm(item)
        self.assertEqual(Alert.objects.get(kind='threshold').status,'open')
        self.confirm(list(c.items.order_by('pk'))[9]);self.assertEqual(Alert.objects.get(kind='threshold').status,'closed')
    def test_sc14_add_to_existing_group(self):
        self.active_mobile();c=self.change('add_lines',[{'product':self.mobile,'quantity':3}]);s.approve_change(self.adv,c)
        for item in c.items.all():self.confirm(item)
        self.assertEqual(self.group.services.count(),15);self.assertEqual(Account.objects.count(),1);self.assertEqual(Contract.objects.count(),1);self.assertEqual(s.account_totals(self.a)[0]['total'],Decimal('150'))
    def test_sc15_equipment_and_work_gate(self):
        c=self.change('connection',[{'product':self.net,'quantity':1}],feasibility='onsite',technical_notes='Router required')
        with self.assertRaises(ValidationError):s.approve_change(self.adv,c)
        w=WorkOrder.objects.create(change=c,assigned_to=self.tech,status='blocked',equipment='Router missing');s.approve_change(self.adv,c)
        with self.assertRaises(ValidationError):self.confirm(c.items.first())
        w.status='done';w.tests='Connectivity successful';w.prerequisites=True;w.save();svc=self.confirm(c.items.first(),equipment='RTR-01')
        self.assertEqual(svc.equipment,'RTR-01');self.assertEqual(svc.speed,20)
    def test_sc16_remote_upgrade_current_requested_applied(self):
        svc=self.active_net();c=self.change('upgrade',[{'product':self.fast,'quantity':1,'target':svc}],feasibility='remote',technical_notes='Remote change confirmed')
        s.approve_change(self.adv,c);svc.refresh_from_db();self.assertEqual(svc.speed,20);self.assertEqual(c.work_orders.count(),0)
        s.fail_item(self.adv,c.items.first(),'Execution failure; retry');svc.refresh_from_db();self.assertEqual(svc.speed,20)
        self.confirm(c.items.first());svc.refresh_from_db();self.assertEqual(svc.speed,100);self.assertEqual(svc.version,2);self.assertIsNone(svc.billing_date);self.assertEqual(Service.objects.count(),1)
        rev=svc.revisions.latest('pk');self.assertEqual(rev.before['speed'],20);self.assertEqual(rev.after['speed'],100)
    def test_concurrent_open_request_rejected(self):
        svc=self.active_net();self.change('upgrade',[{'product':self.fast,'quantity':1,'target':svc}])
        with self.assertRaises(ValidationError):self.change('upgrade',[{'product':self.fast,'quantity':1,'target':svc}])
    def test_version_conflict_preserves_park(self):
        svc=self.active_net();c=self.change('upgrade',[{'product':self.fast,'quantity':1,'target':svc}],feasibility='remote',technical_notes='Test');s.approve_change(self.adv,c);Service.objects.filter(pk=svc.pk).update(version=2)
        with self.assertRaises(ValidationError):self.confirm(c.items.first())
        svc.refresh_from_db();self.assertEqual(svc.speed,20)
    def test_confirmation_requires_billing_source(self):
        c=self.change();s.approve_change(self.adv,c)
        with self.assertRaises(ValidationError):self.confirm(c.items.first(),billing_date=date.today())
        self.assertEqual(Service.objects.count(),0)
    def test_confirmation_evidence_cannot_be_rewritten(self):
        c=self.active_mobile();i=c.items.first()
        with self.assertRaises(ValidationError):s.confirm_item(self.adv,i,reference='DIFFERENT',source='TEST source',evidence='other',technical_at=self.now)
        self.assertEqual(Confirmation.objects.count(),12)
    def test_sales_cannot_apply_confirmation(self):
        c=self.change();s.approve_change(self.adv,c)
        with self.assertRaises(PermissionDenied):s.confirm_item(self.sales,c.items.first(),reference='X',source='X',evidence='X',technical_at=self.now)
    def test_unsigned_contract_rejected(self):
        self.contract.status='draft';self.contract.save()
        with self.assertRaises(ValidationError):self.change()
    def test_separate_account_site_rejected(self):
        other=Account.objects.create(name='Other',external_id='O',owner=self.other);self.site.account=other;self.site.save()
        with self.assertRaises(ValidationError):self.change()
    def test_catalogue_snapshot_stable(self):
        c=self.change();self.mobile.monthly=99;self.mobile.save();self.assertEqual(c.items.first().proposed['monthly'],'10')
    def test_unknown_threshold_basis_blocks_approval(self):
        self.group.count_basis='eligible';self.group.save();c=self.change()
        with self.assertRaises(ValidationError):s.approve_change(self.adv,c)
    def test_projected_below_threshold_blocks_approval(self):
        c=self.change(selections=[{'product':self.mobile,'quantity':9}])
        with self.assertRaises(ValidationError):s.approve_change(self.adv,c)
    def test_option_category_compatibility(self):
        self.active_mobile();p=Product.objects.create(code='OP',name='Option',kind='option',category='Encadrement',monthly=2)
        with self.assertRaises(ValidationError):self.change('migrate',[{'product':p,'quantity':1,'target':self.a.services.first()}])
    def test_change_key_replay_same_request(self):
        c=self.change();again=s.create_change(self.sales,account=self.a,site=self.site,contract=self.contract,cug=self.group,kind='new_cug',key=c.key,selections=[{'product':self.mobile,'quantity':12}],reason='Test business request');self.assertEqual(c.pk,again.pk);self.assertEqual(OrderItem.objects.count(),12)
    def test_import_replay_and_drops(self):
        content=b'account_ref,period,product,amount,currency,source,usage,usage_unit\nA01,2026-09-01,Mob,100,UT,test,100,minutes\nA01,2026-10-01,Mob,60,UT,test,50,minutes\n'
        s.import_revenue(self.analyst,content);self.assertTrue(s.import_revenue(self.analyst,content)['duplicate']);self.assertEqual(Revenue.objects.count(),2);self.assertEqual(Alert.objects.filter(kind='revenue').count(),1);self.assertEqual(Alert.objects.filter(kind='usage').count(),1)
    def test_import_atomic_with_error(self):
        content=b'account_ref,period,product,amount,currency,source,usage,usage_unit\nA01,2026-10-01,Mob,100,UT,test,,\nA01,2026-11-01,Mob,NaN,UT,test,,\n'
        with self.assertRaises(ValidationError):s.import_revenue(self.analyst,content)
        self.assertEqual(Revenue.objects.count(),0)
    def test_nonconsecutive_months_do_not_trigger_drop(self):
        content=b'account_ref,period,product,amount,currency,source,usage,usage_unit\nA01,2026-07-01,Mob,100,UT,test,,\nA01,2026-10-01,Mob,10,UT,test,,\n';s.import_revenue(self.analyst,content);self.assertEqual(Alert.objects.count(),0)
    def test_sync_idempotent_and_conflict(self):
        v=Visit.objects.create(account=self.a,site=self.site,owner=self.sales,objective='Visit',scheduled_at=self.now)
        key=uuid.uuid4();payload={'version':1,'report':'Test report','next_action':'Call','next_due':date.today(),'key':key}
        s.submit_report(self.sales,v,**payload);s.submit_report(self.sales,v,**payload);v.refresh_from_db();self.assertEqual(v.version,2);self.assertEqual(SyncOperation.objects.count(),1)
        with self.assertRaises(ValidationError):s.submit_report(self.sales,v,**{**payload,'key':uuid.uuid4()})
    def test_sync_key_cannot_change_payload(self):
        v=Visit.objects.create(account=self.a,site=self.site,owner=self.sales,objective='Visit',scheduled_at=self.now);key=uuid.uuid4();s.submit_report(self.sales,v,version=1,report='Original',next_action='Call',next_due=date.today(),key=key)
        with self.assertRaises(ValidationError):s.submit_report(self.sales,v,version=1,report='Different',next_action='Call',next_due=date.today(),key=key)
    def test_account_access_denied_direct_and_export(self):
        self.client.force_login(self.other);self.assertEqual(self.client.get(f'/entreprises/{self.a.pk}/').status_code,404);self.assertEqual(self.client.get('/exports/entreprises/').status_code,403);self.assertEqual(self.client.get('/api/sites/').json()['features'],[])
    def test_postgis_geometry_and_radius(self):
        self.client.force_login(self.sales)
        far=Site.objects.create(account=self.a,name='Far',latitude=0,longitude=0);Site.objects.create(account=self.a,name='Unknown')
        data=self.client.get('/api/sites/?radius=1000&lat=-11.66&lon=27.48').json();self.assertEqual(len(data['features']),1);self.assertEqual(data['features'][0]['geometry']['coordinates'],[27.48,-11.66])
        with connection.cursor() as cur:
            cur.execute("SELECT indexname FROM pg_indexes WHERE indexname='tracker_site_location_gist'");self.assertIsNotNone(cur.fetchone())
    def test_tech_no_financial_api(self):
        self.client.force_login(self.tech);self.assertEqual(self.client.get('/revenus/').status_code,403);self.assertEqual(self.client.get('/api/field/visits/').status_code,403)
    def test_csrf_required(self):
        c=Client(enforce_csrf_checks=True);c.force_login(self.sales);self.assertEqual(c.post('/api/field/report/',data='{}',content_type='application/json').status_code,403)
    def test_deactivated_session_refused(self):
        self.client.force_login(self.sales);self.sales.is_active=False;self.sales.save();self.assertEqual(self.client.get('/api/field/visits/').status_code,401)
    def test_quality_source_cannot_be_changed_by_sales(self):
        contact=Contact.objects.create(account=self.a,name='Verified',validated=True);q=QualityCheck.objects.create(account=self.a,contact=contact,reviewer=self.quality,declaration='Original',independent_feedback='Independent');self.client.force_login(self.sales)
        self.assertEqual(self.client.post(f'/modifier/quality/{q.pk}/',{'independent_feedback':'Tampered'}).status_code,403);q.refresh_from_db();self.assertEqual(q.independent_feedback,'Independent')
    def test_primary_pages_render(self):
        c=self.active_mobile();self.client.force_login(self.admin)
        for url in ['/','/entreprises/',f'/entreprises/{self.a.pk}/','/agenda/','/catalogue/','/opportunites/','/commandes/',f'/commandes/{c.pk}/','/operations/','/revenus/','/qualite/','/equipe/','/carte/',f'/entreprises/{self.a.pk}/demande/',f'/entreprises/{self.a.pk}/offre/']:
            with self.subTest(url=url):self.assertEqual(self.client.get(url).status_code,200)
    def test_visit_overlap_rejected(self):
        v=Visit.objects.create(account=self.a,site=self.site,owner=self.sales,objective='First',scheduled_at=self.now,duration=60)
        form=VisitForm({'site':self.site.pk,'objective':'Overlap','scheduled_at':self.now.isoformat(),'duration':60,'status':'proposed'},account=self.a,user=self.sales);self.assertFalse(form.is_valid())
    def test_field_report_api_integration(self):
        v=Visit.objects.create(account=self.a,site=self.site,owner=self.sales,objective='Visit',scheduled_at=self.now);self.client.force_login(self.sales);d={'visit':v.pk,'version':1,'key':str(uuid.uuid4()),'report':'Completed','next_action':'Call','next_due':'2026-12-01'}
        self.assertEqual(self.client.post('/api/field/report/',json.dumps(d),content_type='application/json').status_code,200);self.assertEqual(self.client.post('/api/field/report/',json.dumps(d),content_type='application/json').status_code,200);v.refresh_from_db();self.assertEqual(v.version,2)
    def test_work_completion_requires_tests(self):
        form=WorkOrderForm({'assigned_to':self.tech.pk,'kind':'install','status':'done','reception':'pending'});self.assertFalse(form.is_valid())
    def test_change_key_payload_mismatch_rejected(self):
        c=self.change()
        with self.assertRaises(ValidationError):s.create_change(self.sales,account=self.a,site=self.site,contract=self.contract,cug=self.group,kind='new_cug',key=c.key,selections=[{'product':self.mobile,'quantity':99}],reason='Changed payload')
    def test_sc17_option_only_selected_category(self):
        c=self.change(selections=[{'product':self.mobile,'quantity':8},{'product':self.enc,'quantity':4}]);s.approve_change(self.adv,c)
        for i in c.items.order_by('pk'):self.confirm(i)
        option=Product.objects.create(code='OP',name='B2B option',kind='option',category='Encadrement',monthly=2)
        targets=self.a.services.filter(category='Encadrement');m=self.change('migrate',[{'product':option,'quantity':1,'target':t} for t in targets]);s.approve_change(self.adv,m)
        for i in m.items.order_by('pk'):self.confirm(i)
        self.assertEqual(self.a.services.filter(monthly=22).count(),4);self.assertEqual(self.a.services.filter(monthly=10).count(),8);self.assertEqual(Service.objects.count(),12)
    def test_private_pdf_upload_and_download_scope(self):
        from django.core.files.uploadedfile import SimpleUploadedFile
        from django.test import override_settings
        import tempfile
        with tempfile.TemporaryDirectory() as directory,override_settings(MEDIA_ROOT=directory):
            self.client.force_login(self.sales)
            response=self.client.post(f'/entreprises/{self.a.pk}/document/',{'title':'Signed sample','file':SimpleUploadedFile('sample.pdf',b'%PDF-1.4\nTest PDF',content_type='application/pdf')});self.assertEqual(response.status_code,302)
            doc=Document.objects.get();self.assertEqual(len(doc.digest),64);download=self.client.get(f'/documents/{doc.pk}/');self.assertEqual(download.status_code,200);self.assertTrue(b''.join(download.streaming_content).startswith(b'%PDF-'))
            self.client.force_login(self.other);self.assertEqual(self.client.get(f'/documents/{doc.pk}/').status_code,404)
    def test_account_import_repeated_does_not_duplicate(self):
        from django.core.files.uploadedfile import SimpleUploadedFile
        self.client.force_login(self.adv);content=b'reference,nom,segment,secteur\nB01,Beta Ltd,PME,Services\n'
        for _ in range(2):self.assertEqual(self.client.post('/entreprises/import/',{'file':SimpleUploadedFile('accounts.csv',content)}).status_code,302)
        self.assertEqual(Account.objects.filter(external_id='B01').count(),1)
    def test_prospect_sync_duplicate_and_scope(self):
        self.client.force_login(self.sales);d={'key':str(uuid.uuid4()),'name':'New prospect','next_action':'Qualify'}
        self.assertEqual(self.client.post('/api/field/prospect/',json.dumps(d),content_type='application/json').status_code,201)
        self.assertEqual(self.client.post('/api/field/prospect/',json.dumps(d),content_type='application/json').status_code,200)
        self.assertEqual(Account.objects.filter(name='New prospect').count(),1)
    def test_confirmation_future_date_rejected(self):
        c=self.change();s.approve_change(self.adv,c)
        with self.assertRaises(ValidationError):s.confirm_item(self.adv,c.items.first(),reference='R',source='Test',evidence='Test',technical_at=timezone.now()+timedelta(days=1))
    def test_csv_export_neutralizes_formula_with_whitespace(self):
        self.a.name='  =FORMULA()';self.a.save();self.client.force_login(self.analyst)
        response=self.client.get('/exports/entreprises/');self.assertEqual(response.status_code,200);self.assertIn("'  =FORMULA()",response.content.decode('utf-8'))

class FieldFrontendTests(TestCase):
    def test_public_shell_contains_no_private_records(self):
        from field_app.app import app
        c=app.test_client();r=c.get('/');self.assertEqual(r.status_code,200);self.assertIn(b'ESPACE TERRAIN',r.data);self.assertNotIn(b'PME Atlas',r.data)
        self.assertEqual(c.get('/api/unknown/').status_code,404);self.assertEqual(c.post('/api/visits/').status_code,404)
    def test_proxy_outage_reports_error_and_disables_cache(self):
        from field_app.app import app
        from unittest.mock import patch
        from urllib.error import URLError
        with patch('field_app.app.urlopen',side_effect=URLError('unavailable')):
            r=app.test_client().get('/api/session/');self.assertEqual(r.status_code,503);self.assertEqual(r.headers['Cache-Control'],'no-store')
    def test_worker_excludes_api_and_private_cache(self):
        from field_app.app import app
        r=app.test_client().get('/sw.js');self.assertEqual(r.status_code,200);self.assertIn(b"e.request.method!=='GET'",r.data)

class ConcurrencyTests(ScenarioMixin,TransactionTestCase):
    def setUp(self):self.make_data()
    def test_parallel_confirmations_apply_once(self):
        c=self.change();s.approve_change(self.adv,c);item=c.items.first();user_id=self.adv.pk;now=self.now
        def apply(_):
            close_old_connections()
            try:
                user=get_user_model().objects.get(pk=user_id);i=OrderItem.objects.get(pk=item.pk)
                return s.confirm_item(user,i,reference='RACE',source='TEST',evidence='same reference',technical_at=now).pk
            finally:
                from django.db import connections
                connections.close_all()
        with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(apply,[1,2]))
        self.assertEqual(results[0],results[1]);self.assertEqual(Service.objects.count(),1);self.assertEqual(Confirmation.objects.count(),1)
