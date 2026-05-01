from django.db import models

# Create your models here.
from django.db import models

class Donation(models.Model):
    amount = models.IntegerField()
    stripe_session_id = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"£{self.amount} - {self.stripe_session_id}"