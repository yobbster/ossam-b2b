from django.http import JsonResponse
from django.db import connection

def readiness(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute('SELECT EXISTS (SELECT 1 FROM pg_extension WHERE extname = %s)',['postgis'])
            ready=cursor.fetchone()[0]
        return JsonResponse({'status':'ok' if ready else 'unavailable'},status=200 if ready else 503)
    except Exception:return JsonResponse({'status':'unavailable'},status=503)
