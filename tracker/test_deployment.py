from unittest import TestCase as UnitTestCase
from django.test import TestCase,override_settings
from django.core.files.base import ContentFile
from django.core.exceptions import ValidationError
from config.database import from_url
from .storage import DatabaseDocumentStorage
from .models import PrivateFile

class DatabaseUrlTests(UnitTestCase):
    def test_cloud_url_decodes_and_requires_tls(self):
        db=from_url('postgresql://demo:p%40ss%3Aword@db.example.invalid/app?sslmode=require',cloud=True)
        self.assertEqual(db['PASSWORD'],'p@ss:word');self.assertEqual(db['OPTIONS']['sslmode'],'require');self.assertEqual(db['CONN_MAX_AGE'],0);self.assertTrue(db['DISABLE_SERVER_SIDE_CURSORS'])
    def test_cloud_rejects_tls_disabled(self):
        with self.assertRaises(ValueError):from_url('postgres://u:p@db.example.invalid/app?sslmode=disable',cloud=True)
    def test_other_database_backends_rejected(self):
        with self.assertRaises(ValueError):from_url('sqlite:///tmp/data.sqlite')

class PrivateStorageTests(TestCase):
    def test_persists_across_storage_instances(self):
        name=DatabaseDocumentStorage().save('private/test.pdf',ContentFile(b'%PDF-1.4 test'))
        other=DatabaseDocumentStorage();self.assertTrue(other.exists(name));self.assertEqual(other.open(name).read(),b'%PDF-1.4 test');self.assertEqual(other.size(name),13)
        with self.assertRaises(NotImplementedError):other.url(name)
    @override_settings(MAX_DOCUMENT_BYTES=8)
    def test_upload_limit_rejects_without_partial_record(self):
        with self.assertRaises(ValidationError):DatabaseDocumentStorage().save('private/big.pdf',ContentFile(b'123456789'))
        self.assertEqual(PrivateFile.objects.count(),0)
    def test_readiness_checks_postgis(self):
        response=self.client.get('/health/ready/');self.assertEqual(response.status_code,200);self.assertEqual(response.json(),{'status':'ok'})
