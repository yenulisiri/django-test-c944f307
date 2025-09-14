from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import CalculatorState

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculator_state = CalculatorState.objects.create(result=10.5)
        self.assertEqual(calculator_state.result, 10.5)
        self.assertIsInstance(calculator_state, CalculatorState)

    def test_model_methods(self):
        calculator_state = CalculatorState.objects.create(result=25.0)
        self.assertEqual(str(calculator_state), "Current Result: 25.0")