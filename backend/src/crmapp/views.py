from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Company, Customer, Interaction
from .serializers import (
    CompanySerializer, 
    CustomerDetailSerializer, 
    InteractionSerializer
)

# --- Paginación personalizada para Interacciones  ---
class StandardResultsSetPagination(PageNumberPagination):
    """
    Define un set de paginación estándar para mejorar la experiencia de usuario
    y evitar la carga masiva de datos.
    """
    page_size = 20 # 20 interacciones por página
    page_size_query_param = 'page_size'
    max_page_size = 100

# --- 1. ViewSet de Compañías ---
class CompanyViewSet(viewsets.ModelViewSet):
    # Consulta optimizada (solo 200 registros, no necesita optimización de filtrado masivo)
    queryset = Company.objects.all().order_by('name')
    serializer_class = CompanySerializer
    # Usaremos el filtro básico para Companies
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name']
    # authentication_classes = [JWTAuthentication] # Usar si se requiere Auth
    permission_classes = [IsAuthenticated]


# --- 2. ViewSet de Clientes ---
class CustomerViewSet(viewsets.ModelViewSet):
    # Consulta optimizada (solo 1000 registros, no necesita optimización de filtrado masivo)
    queryset = Customer.objects.select_related('company', 'representative').all()
    serializer_class = CustomerDetailSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['full_name', 'company__name', 'representative__username']
    permission_classes = [IsAuthenticated]


# --- 3. ViewSet de Interacciones (Optimización Clave para 500k) ---
class InteractionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para Interacciones. Usamos ReadOnlyModelViewSet para solo permitir
    la lectura (GET) de los datos masivos.
    
    Implementa:
    1. select_related para evitar el problema N+1.
    2. Paginación para limitar la carga a 20 registros.
    3. Filtrado por DjangoFilterBackend.
    """
    # Usamos ReadOnlyModelViewSet porque la creación/edición de 500k registros es poco práctica
    # Consulta optimizada: Usar select_related para traer Company y Representative en la misma consulta
    queryset = Interaction.objects.select_related('customer', 'customer__company', 'customer__representative').all()
    serializer_class = InteractionSerializer
    pagination_class = StandardResultsSetPagination # Aplicar Paginación
    permission_classes = [IsAuthenticated]

    # Configuraciones CRUCIALES para el Alto Rendimiento en 500k registros
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    # Filtros exactos permitidos (ej. /api/crm/interactions/?interaction_type=CALL)
    filterset_fields = ['interaction_type', 'customer']
    
    # Campos de búsqueda (ej. /api/crm/interactions/?search=2024-01) - Requiere TextSearch en PostgreSQL
    # NOTA: Para un rendimiento real en búsqueda de 500k, PostgreSQL FTS (Full Text Search) es mejor.
    search_fields = ['interaction_type'] 
    
    # Campos de ordenamiento (ej. /api/crm/interactions/?ordering=-interaction_date)
    ordering_fields = ['interaction_date', 'created_at'] 
    ordering = ['-interaction_date'] # Orden por defecto: más recientes primero