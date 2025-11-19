# backend/src/crmapp/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CompanyViewSet, CustomerViewSet, InteractionViewSet

# Crea un router que gestiona automáticamente las rutas RESTful
router = DefaultRouter()

# Registramos los tres ViewSets
# Esto genera automáticamente las rutas: /companies/, /customers/, /interactions/
router.register(r'companies', CompanyViewSet, basename='company')
router.register(r'customers', CustomerViewSet, basename='customer')
# El ViewSet de rendimiento para los 500k registros
router.register(r'interactions', InteractionViewSet, basename='interaction') 

urlpatterns = [
    # Incluimos todas las rutas generadas por el router en la raíz de la aplicación (api/crm/)
    path('', include(router.urls)),
]