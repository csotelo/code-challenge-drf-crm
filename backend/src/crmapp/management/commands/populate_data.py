from django.core.management.base import BaseCommand
from crmapp.services.data_populator import DataPopulatorService

class Command(BaseCommand):
    """Management command to populate the database with fictitious data."""
    help = 'Populates the database with 3 Users, 1000 Customers, and 500k Interactions.'

    def handle(self, *args, **options):
        """Handles the command execution."""
        service = DataPopulatorService()
        try:
            service.generate_all_data()
            self.stdout.write(self.style.SUCCESS('Successfully populated all CRM data.'))
        except Exception as e:
            self.stderr.write(self.style.ERROR(f'Data population failed: {e}'))