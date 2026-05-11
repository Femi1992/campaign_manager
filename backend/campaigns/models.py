from decimal import Decimal
from django.db import models

# The below should be in a config file and imported, but for simplicity, I define them here
_WARNING_THRESHOLD = Decimal('0.8')
_OVERSPENT_THRESHOLD = Decimal('1.0')


class Campaign(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)
    budget = models.DecimalField(max_digits=12, decimal_places=2)
    spend = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return self.name

    # This is should probably be a service layer method, but for simplicity, I put it here
    @property
    def status(self):
        if self.budget == 0:
            return 'No Budget'
        ratio = self.spend / self.budget
        if ratio < _WARNING_THRESHOLD:
            return 'OK'
        elif ratio < _OVERSPENT_THRESHOLD:
            return 'Warning'
        else:
            return 'Overspent'
