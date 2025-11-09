from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('', views.index, name='index'),
    path('categorias/', views.categorias, name='categorias'),
    path('categorias/<int:categoria_id>/', views.categoria_detalhes, name='categoria_detalhes'),
    path('buscar/', views.buscar, name='buscar'),
    path('receita/<int:receita_id>/', views.receita_detalhes, name='receita_detalhes'),
    
    # Admin
    path('admin/login/', views.admin_login, name='admin_login'),
    path('admin/logout/', views.admin_logout, name='admin_logout'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/recipes/new/', views.admin_nova_receita, name='admin_nova_receita'),
    path('admin/recipes/<int:receita_id>/edit/', views.admin_editar_receita, name='admin_editar_receita'),
    path('admin/recipes/<int:receita_id>/delete/', views.admin_deletar_receita, name='admin_deletar_receita'),
]
