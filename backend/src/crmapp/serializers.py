from rest_framework import serializers
from .models import Company, Customer, Interaction

# --- 1. Serializer de Compañías (Base) ---
class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ['id', 'name', 'created_at', 'updated_at']

# --- 2. Serializer de Clientes (Detalle) ---
class CustomerDetailSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    # Mostramos el nombre del representante (User)
    representative_name = serializers.CharField(source='representative.username', read_only=True)

    class Meta:
        model = Customer
        fields = [
            'id', 'full_name', 'date_of_birth', 'formatted_birthday', 
            'company', 'representative', 'representative_name', 
            'created_at', 'updated_at'
        ]
        # Hacemos que 'representative' sea solo de lectura si quieres solo el nombre.
        read_only_fields = ['representative'] 

# --- 3. Serializer de Interacciones (Principal y Optimizado) ---
class InteractionSerializer(serializers.ModelSerializer):
    # Usamos un serializer anidado ligero para no cargar todos los datos del cliente
    customer_info = CustomerDetailSerializer(source='customer', read_only=True)
    
    class Meta:
        model = Interaction
        fields = [
            'id', 'customer', 'customer_info', 'interaction_type', 
            'interaction_date', 'time_since_interaction', 'created_at'
        ]
        read_only_fields = ['customer']