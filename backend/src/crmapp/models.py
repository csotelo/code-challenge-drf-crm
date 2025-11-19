from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timesince

User = get_user_model()

# --- Utility Mixins ---
class TimeStampedModel(models.Model):
    """Abstract model for creation/update timestamps."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

# --- Modelos del Negocio ---

class Company(TimeStampedModel):
    """Model representing a client company."""
    name = models.CharField(max_length=255, unique=True)
    
    class Meta:
        verbose_name_plural = "Companies"

class Customer(TimeStampedModel):
    """Model representing a specific customer associated with a company and a rep."""
    full_name = models.CharField(max_length=255) 
    date_of_birth = models.DateField(null=True, blank=True) 
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='customers')
    representative = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_customers')

    @property
    def formatted_birthday(self):
        """Returns the birthday in 'Month Day' format (e.g., February 5)."""
        if self.date_of_birth:
            return self.date_of_birth.strftime("%B %d")
        return "N/A"

class Interaction(TimeStampedModel):
    """Model for recording customer interactions (Call, Email, SMS, etc.)."""
    INTERACTION_TYPES = [
        ('CALL', 'Call'), ('EMAIL', 'Email'), ('SMS', 'SMS'),
        ('FB', 'Facebook'), ('MEET', 'Meeting'), ('OTHER', 'Other'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='interactions')
    interaction_type = models.CharField(max_length=10, choices=INTERACTION_TYPES)
    interaction_date = models.DateTimeField()
    
    class Meta:
        ordering = ['-interaction_date']
        
    @property
    def time_since_interaction(self):
        """Returns the time elapsed since the interaction date (e.g., 1 day ago)."""
        return f"{timesince.timesince(self.interaction_date)} ago"