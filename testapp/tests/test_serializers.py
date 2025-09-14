from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import CalculatorState
from testapp.serializers import CalculatorStateSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_state = CalculatorState.objects.create(result=42.0)
            
    def test_serializer_valid_data(self):
        serializer = CalculatorStateSerializer(self.calculator_state)
        expected_data = {'id': self.calculator_state.id, 'result': 42.0}
        self.assertEqual(serializer.data, expected_data)
            
    def test_serializer_create(self):
        data = {'result': 123.45}
        serializer = CalculatorStateSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculator_state = serializer.save()
        self.assertEqual(calculator_state.result, 123.45)