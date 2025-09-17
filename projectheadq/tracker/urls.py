from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.contrib.auth.views import LogoutView
from django.contrib.auth.urls import views as auth_views

urlpatterns = [
    
    # path('', views.login,name='login'),
    path('logout/', views.logout_view, name='logout'), 
    path('list/', views.transaction_list,name='transaction_list'),
    path('add/', views.add_transaction,name='add_transaction'),
    path('<int:transaction_id>/edit/', views.edit_transaction,name='edit_transaction'),
    path('<int:transaction_id>/delete/', views.transaction_delete,name='transaction_delete'),
    path('register/', views.Register, name='register') ,
    
]