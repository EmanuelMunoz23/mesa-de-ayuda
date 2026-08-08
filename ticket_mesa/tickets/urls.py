from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('panel/', views.panel_view, name='panel'),
    path('usuarios/nuevo/', views.crear_usuario, name='crear_usuario'),
    path('tickets/nuevo/', views.crear_ticket, name='crear_ticket'),
    path('tickets/', views.listar_tickets, name='listar_tickets'),
    path('tickets/<int:ticket_id>/', views.ver_ticket, name='ver_ticket'),
    path('tickets/<int:ticket_id>/escalar/', views.escalar_ticket, name='escalar_ticket'),
    
]