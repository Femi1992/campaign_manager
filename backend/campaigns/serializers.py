from rest_framework import serializers
from .models import Campaign


class CampaignSerializer(serializers.ModelSerializer):
    status = serializers.ReadOnlyField()

    class Meta:
        model = Campaign
        fields = ['id', 'name', 'budget', 'spend', 'status', 'created_at']

    def validate_budget(self, value):
        if value <= 0:
            raise serializers.ValidationError("Budget must be greater than 0.")
        return value

    def validate_spend(self, value):
        if value < 0:
            raise serializers.ValidationError("Spend must be greater than or equal to 0.")
        return value
