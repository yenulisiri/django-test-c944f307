from django.contrib.auth.models import User
from rest_framework import serializers
from .models import CalculatorState

class CalculatorStateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CalculatorState
        fields = ['id', 'result']
        read_only_fields = ['id']