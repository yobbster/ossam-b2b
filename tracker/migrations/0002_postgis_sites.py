from django.db import migrations

class Migration(migrations.Migration):
    dependencies=[('tracker','0001_initial')]
    operations=[migrations.RunSQL('CREATE EXTENSION IF NOT EXISTS postgis;',migrations.RunSQL.noop),migrations.RunSQL('''
        ALTER TABLE tracker_site ADD COLUMN location geography(Point,4326)
        GENERATED ALWAYS AS (
            CASE WHEN longitude IS NULL OR latitude IS NULL THEN NULL
            ELSE ST_SetSRID(ST_MakePoint(longitude::double precision,latitude::double precision),4326)::geography END
        ) STORED;
        CREATE INDEX tracker_site_location_gist ON tracker_site USING GIST(location);
        ALTER TABLE tracker_site ADD CONSTRAINT valid_latitude CHECK (latitude BETWEEN -90 AND 90);
        ALTER TABLE tracker_site ADD CONSTRAINT valid_longitude CHECK (longitude BETWEEN -180 AND 180);
    ''','''ALTER TABLE tracker_site DROP COLUMN location; ALTER TABLE tracker_site DROP CONSTRAINT valid_latitude; ALTER TABLE tracker_site DROP CONSTRAINT valid_longitude;''')]
