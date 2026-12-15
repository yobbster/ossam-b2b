"""Apply schema to the dedicated hosted DB. Never seeds users or data at build time."""
import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
for key in ('MIGRATION_DATABASE_URL','DATABASE_URL_UNPOOLED','POSTGRES_URL_NON_POOLING'):
    if os.environ.get(key):
        os.environ['DATABASE_URL']=os.environ[key]
        break
os.environ.setdefault('DJANGO_SETTINGS_MODULE','config.settings')
import django
django.setup()
from django.core.management import call_command
from django.db import connection
with connection.cursor() as cursor:
    cursor.execute("SELECT pg_advisory_lock(hashtext('ossam_b2b_schema'))")
try:call_command('migrate',interactive=False)
finally:
    with connection.cursor() as cursor:cursor.execute("SELECT pg_advisory_unlock(hashtext('ossam_b2b_schema'))")
connection.close()
