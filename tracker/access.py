from django.core.exceptions import PermissionDenied
from django.db.models import Q
from .models import Account, Profile

def role(user):
    if user.is_superuser: return 'admin'
    try: return user.profile.role
    except Profile.DoesNotExist: return 'sales'

def require_role(user,*roles):
    if role(user) not in roles and role(user)!='admin': raise PermissionDenied

def accounts_for(user):
    if role(user) in ('admin','manager','adv','quality','analyst','support'): return Account.objects.all()
    if role(user)=='tech':
        return Account.objects.filter(Q(changes__work_orders__assigned_to=user)|Q(visits__technician=user)).distinct()
    return Account.objects.filter(owner=user)

def can_price(user): return role(user) not in ('tech',)
