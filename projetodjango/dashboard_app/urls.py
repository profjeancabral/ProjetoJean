from django.urls import path
from . import views

urlpatterns = [
# Mapeia a URL raiz da aplicação para a view `consulta_boletim`.
# Ex: http://127.0.0.1:8000/dashboard/
path('importar', views.importacao_excel, name='importacao_excel'),
]