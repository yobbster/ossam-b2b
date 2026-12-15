"""Parse a PostgreSQL URL without logging credentials or accepting another backend."""
from urllib.parse import urlsplit, parse_qs, unquote

def from_url(value,cloud=False):
    url=urlsplit(value)
    if url.scheme not in ('postgres','postgresql') or not url.hostname or not url.path.strip('/'):
        raise ValueError('DATABASE_URL must be a PostgreSQL connection URL')
    query=parse_qs(url.query)
    options={'connect_timeout':10}
    for key in ('sslmode','channel_binding','sslrootcert'):
        if query.get(key):options[key]=query[key][-1]
    if cloud and options.get('sslmode','require') not in ('require','verify-ca','verify-full'):
        raise ValueError('Hosted PostgreSQL requires TLS')
    if cloud:options.setdefault('sslmode','require')
    return {'ENGINE':'django.db.backends.postgresql','NAME':unquote(url.path.lstrip('/')),'USER':unquote(url.username or ''),'PASSWORD':unquote(url.password or ''),'HOST':url.hostname,'PORT':url.port or 5432,'CONN_MAX_AGE':0 if cloud else 60,'CONN_HEALTH_CHECKS':True,'DISABLE_SERVER_SIDE_CURSORS':cloud,'OPTIONS':options}
