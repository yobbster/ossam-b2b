from django.conf import settings
from .access import role,can_price
def ui(request):
    return {'role':role(request.user) if request.user.is_authenticated else '', 'can_price':can_price(request.user) if request.user.is_authenticated else False,'demo_mode':settings.DEMO_MODE,'field_app_url':settings.FIELD_APP_URL}
