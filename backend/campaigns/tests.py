from decimal import Decimal
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Campaign


class CampaignModelTest(TestCase):
    def test_status_ok(self):
        campaign = Campaign(name='Test', budget=Decimal('1000.00'), spend=Decimal('500.00'))
        self.assertEqual(campaign.status, 'OK')

    def test_status_warning(self):
        campaign = Campaign(name='Test', budget=Decimal('1000.00'), spend=Decimal('850.00'))
        self.assertEqual(campaign.status, 'Warning')

    def test_status_overspent(self):
        campaign = Campaign(name='Test', budget=Decimal('1000.00'), spend=Decimal('1200.00'))
        self.assertEqual(campaign.status, 'Overspent')

    def test_status_exactly_at_limit(self):
        campaign = Campaign(name='Test', budget=Decimal('1000.00'), spend=Decimal('1000.00'))
        self.assertEqual(campaign.status, 'Overspent')

    def test_status_zero_budget(self):
        campaign = Campaign(name='Test', budget=Decimal('0.00'), spend=Decimal('0.00'))
        self.assertEqual(campaign.status, 'Overspent')

    def test_status_at_80_percent(self):
        campaign = Campaign(name='Test', budget=Decimal('1000.00'), spend=Decimal('800.00'))
        self.assertEqual(campaign.status, 'Warning')

    def test_status_just_below_warning(self):
        campaign = Campaign(name='Test', budget=Decimal('1000.00'), spend=Decimal('799.99'))
        self.assertEqual(campaign.status, 'OK')

    def test_status_just_below_overspent(self):
        campaign = Campaign(name='Test', budget=Decimal('1000.00'), spend=Decimal('999.99'))
        self.assertEqual(campaign.status, 'Warning')


class CampaignAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.list_url = '/api/campaigns/'

    def test_create_campaign(self):
        data = {'name': 'Spring Sale', 'budget': '5000.00', 'spend': '1000.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], 'Spring Sale')
        self.assertEqual(response.data['status'], 'OK')

    def test_create_campaign_returns_status_field(self):
        data = {'name': 'Warning Campaign', 'budget': '1000.00', 'spend': '900.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 'Warning')

    def test_list_campaigns(self):
        Campaign.objects.create(name='Campaign A', budget=Decimal('1000.00'), spend=Decimal('100.00'))
        Campaign.objects.create(name='Campaign B', budget=Decimal('2000.00'), spend=Decimal('1800.00'))
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_list_campaigns_ordered_by_created_at(self):
        Campaign.objects.create(name='First', budget=Decimal('1000.00'), spend=Decimal('0.00'))
        Campaign.objects.create(name='Second', budget=Decimal('1000.00'), spend=Decimal('0.00'))
        response = self.client.get(self.list_url)
        self.assertEqual(response.data[0]['name'], 'First')
        self.assertEqual(response.data[1]['name'], 'Second')

    def test_create_campaign_invalid_budget(self):
        data = {'name': 'Bad Budget', 'budget': '-100.00', 'spend': '0.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('budget', response.data)

    def test_create_campaign_zero_budget(self):
        data = {'name': 'Zero Budget', 'budget': '0.00', 'spend': '0.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('budget', response.data)

    def test_create_campaign_negative_spend(self):
        data = {'name': 'Negative Spend', 'budget': '1000.00', 'spend': '-50.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('spend', response.data)

    def test_create_campaign_duplicate_name(self):
        Campaign.objects.create(name='Duplicate', budget=Decimal('1000.00'), spend=Decimal('0.00'))
        data = {'name': 'Duplicate', 'budget': '2000.00', 'spend': '0.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_campaign_missing_name(self):
        data = {'budget': '1000.00', 'spend': '0.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)

    def test_create_campaign_missing_budget(self):
        data = {'name': 'No Budget', 'spend': '0.00'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('budget', response.data)

    def test_list_empty(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])
