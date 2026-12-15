from django.urls import path, include
from django.contrib.auth import views as auth_views
from tracker.health import readiness

urlpatterns = [
    path('health/ready/',readiness,name='readiness'),
    path('connexion/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('deconnexion/', auth_views.LogoutView.as_view(), name='logout'),
    path('', include('tracker.urls')),
]
