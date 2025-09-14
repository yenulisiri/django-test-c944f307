from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import CalculatorState
from .serializers import CalculatorStateSerializer

class CalculatorAPIView(APIView):
    """
    API endpoint for performing basic calculator operations.
    """
    def get(self, request):
        """
        Retrieve the current calculator state (result).
        """
        calculator_state = CalculatorState.objects.first()
        if not calculator_state:
            calculator_state = CalculatorState.objects.create(result=0.0)
        serializer = CalculatorStateSerializer(calculator_state)
        return Response(serializer.data)

    def post(self, request):
        """
        Perform a calculation operation.
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({"error": "Missing required parameters."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format."}, status=status.HTTP_400_BAD_REQUEST)

        calculator_state = CalculatorState.objects.first()
        if not calculator_state:
            calculator_state = CalculatorState.objects.create(result=0.0)

        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                return Response({"error": "Cannot divide by zero."}, status=status.HTTP_400_BAD_REQUEST)
            result = num1 / num2
        else:
            return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

        calculator_state.result = result
        calculator_state.save()
        serializer = CalculatorStateSerializer(calculator_state)
        return Response(serializer.data)

    def put(self, request):
        """
        Reset the calculator state to 0.0.
        """
        calculator_state = CalculatorState.objects.first()
        if not calculator_state:
            calculator_state = CalculatorState.objects.create(result=0.0)
        calculator_state.result = 0.0
        calculator_state.save()
        serializer = CalculatorStateSerializer(calculator_state)
        return Response(serializer.data)