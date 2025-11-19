from faker import Faker
from django.db import transaction
from django.contrib.auth import get_user_model
from datetime import timedelta, date, datetime
import random
import pytz

from crmapp.models import Company, Customer, Interaction

# Inicialización de Faker con localización
fake = Faker(['en_US', 'es_ES'])
User = get_user_model()

# Definición de Constantes de POBIMIENTO
NUM_REPRESENTATIVES = 3
NUM_COMPANIES = 200
NUM_CUSTOMERS = 1000
INTERACTIONS_PER_CUSTOMER = 500 # Esto nos dará 500 * 1000 = 500,000 interacciones

class DataPopulatorService:
    """
    Service responsible for generating and populating massive amounts of 
    fictitious data into the database.
    Adheres to SRP (Single Responsibility Principle).
    """

    def __init__(self):
        """
        Initializes the service and the timezone for date handling.
        """
        self.tz = pytz.timezone('America/Lima')

    def generate_all_data(self):
        """
        Orchestrates the data generation process.
        """
        print("Starting data population...")
        
        # 1. Limpieza de datos
        self._clean_existing_data()
        
        # 2. Creación de Usuarios (Representantes)
        reps = self._create_representatives()
        
        # 3. Creación de Compañías
        companies = self._create_companies()
        
        # 4. Creación de Clientes
        customers = self._create_customers(companies, reps)

        # 5. Creación de Interacciones (La parte pesada)
        self._create_interactions(customers)

        print(f"\n✅ Data population complete. Total Interactions: {Interaction.objects.count()}")

    def _clean_existing_data(self):
        """Removes all existing data before population."""
        print("Cleaning previous data...")
        Interaction.objects.all().delete()
        Customer.objects.all().delete()
        Company.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()

    @transaction.atomic
    def _create_representatives(self):
        """Creates the sales representatives (Users)."""
        reps = []
        for i in range(NUM_REPRESENTATIVES):
            username = f'sales_rep_{i+1}'
            rep, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': fake.email(),
                    'first_name': fake.first_name(),
                    'last_name': fake.last_name(),
                    'is_staff': True
                }
            )
            reps.append(rep)
        print(f"-> Created/Ensured {len(reps)} Representatives.")
        return reps

    @transaction.atomic
    def _create_companies(self):
        """Creates the fictitious companies."""
        companies = []
        for _ in range(NUM_COMPANIES):
            company_name = fake.company()
            companies.append(Company(name=company_name))
            
        # Bulk Create para eficiencia
        Company.objects.bulk_create(companies, ignore_conflicts=True)
        print(f"-> Created {Company.objects.count()} Companies.")
        return list(Company.objects.all()) # Recargar la lista

    @transaction.atomic
    def _create_customers(self, companies, reps):
        """Creates customers and assigns them randomly."""
        customers = []
        for _ in range(NUM_CUSTOMERS):
            birth_date = fake.date_of_birth(minimum_age=18, maximum_age=65)
            customer = Customer(
                full_name=fake.name(),
                date_of_birth=birth_date,
                company=random.choice(companies),
                representative=random.choice(reps)
            )
            customers.append(customer)
            
        Customer.objects.bulk_create(customers)
        print(f"-> Created {len(customers)} Customers.")
        return customers

    @transaction.atomic
    def _create_interactions(self, customers):
        """Creates 500,000 interactions in batches."""
        interactions = []
        interaction_types = [item[0] for item in Interaction.INTERACTION_TYPES]
        
        print(f"-> Generating {INTERACTIONS_PER_CUSTOMER * len(customers)} interactions...")
        
        for customer in customers:
            for _ in range(INTERACTIONS_PER_CUSTOMER):
                # Generar fecha de interacción reciente
                random_days = random.randint(1, 365)
                interaction_dt = datetime.now(self.tz) - timedelta(days=random_days, hours=random.randint(1, 23))

                interaction = Interaction(
                    customer=customer,
                    interaction_type=random.choice(interaction_types),
                    interaction_date=interaction_dt
                )
                interactions.append(interaction)
                
            # Insertar en lotes de 50,000 para optimizar Postgres
            if len(interactions) >= 50000:
                Interaction.objects.bulk_create(interactions)
                print(f"   Batch inserted. Total interactions: {Interaction.objects.count()}")
                interactions = []
        
        # Insertar el lote final
        if interactions:
            Interaction.objects.bulk_create(interactions)
            print(f"   Final batch inserted. Total interactions: {Interaction.objects.count()}")