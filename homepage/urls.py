from django.urls import path
from . import views
from .views import HTMXLoginView, HTMXLogoutView

urlpatterns = [
    path('', views.homepage, name="home"),
    path('accounts/login/', HTMXLoginView.as_view(), name="login"),
    path('accounts/logout/', HTMXLogoutView.as_view(), name="logout")
]
