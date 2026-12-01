"""Create an isolated local demo DB. Never connects to an existing operator database."""
import os,sys,secrets,json
from pathlib import Path
import psycopg
from psycopg import sql
ROOT=Path(__file__).resolve().parents[1]
if (ROOT/'.env.local').exists():
    print('Local environment already configured. No credentials changed.');sys.exit(0)
password=secrets.token_urlsafe(24)
admin_password=secrets.token_urlsafe(24)
with psycopg.connect(host='127.0.0.1',port=55432,user='b2b_local',dbname='postgres',autocommit=True) as c:
    c.execute(sql.SQL('CREATE ROLE b2b_app LOGIN CREATEDB PASSWORD {}').format(sql.Literal(password)))
    c.execute('CREATE DATABASE b2b_postgis_template OWNER b2b_app')
with psycopg.connect(host='127.0.0.1',port=55432,user='b2b_local',dbname='b2b_postgis_template',autocommit=True) as c:c.execute('CREATE EXTENSION postgis')
with psycopg.connect(host='127.0.0.1',port=55432,user='b2b_local',dbname='postgres',autocommit=True) as c:
    c.execute('CREATE DATABASE b2b_tracker OWNER b2b_app TEMPLATE b2b_postgis_template')
    c.execute(sql.SQL('ALTER ROLE b2b_local PASSWORD {}').format(sql.Literal(admin_password)))
env='\n'.join(['DEBUG=1','DEMO_MODE=1','SECRET_KEY='+secrets.token_urlsafe(48),'PGHOST=127.0.0.1','PGPORT=55432','PGDATABASE=b2b_tracker','PGUSER=b2b_app','PGPASSWORD='+password,'PGTEST_TEMPLATE=b2b_postgis_template','ALLOWED_HOSTS=127.0.0.1,localhost,testserver'])+'\n'
(ROOT/'.env.local').write_text(env,encoding='utf-8')
(ROOT/'work/local/pg_admin.json').write_text(json.dumps({'user':'b2b_local','password':admin_password,'port':55432}),encoding='utf-8')
# Restrict the initialized loopback-only cluster to password authentication after bootstrap.
(ROOT/'work/local/pgdata/pg_hba.conf').write_text('host all all 127.0.0.1/32 scram-sha-256\nhost all all ::1/128 scram-sha-256\n',encoding='utf-8')
print('Isolated PostgreSQL/PostGIS database ready. Local credentials stored in ignored files.')
