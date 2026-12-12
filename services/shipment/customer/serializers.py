from rest_framework import serializers
from .models import Customer


class CreateCustomerSerializer(serializers.Serializer):
    customer_type = serializers.ChoiceField(
        choices=Customer.Type.choices
    )
    first_name = serializers.CharField(
        max_length=100
    )
    last_name = serializers.CharField(
        max_length=100
    )
    email = serializers.EmailField()
    phone_number = serializers.CharField(
        max_length=16
    )
    country_code = serializers.ChoiceField(
        choices=Customer.CountryCode.choices
    )


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'customer_number', 'customer_type', 'first_name', 'last_name',
                  'email', 'phone_number', 'country_code', 'status', 'created_at', 'updated_at']
