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
    phone_number = serializers.RegexField(
        regex=r'r"\A\+[1-9][0-9]{7,14}\Z"',
        max_length=16,
        blank=False,
        error_messages={
            'invalid': 'The phone number must be a valid mobile number!'
        }
    )
    country_code = serializers.ChoiceField(
        choices=Customer.CountryCode.choices
    )

    def validate_email(self, value):
        normalized_email = value.strip().lower()

        if Customer.objects.filter(
            email_iexact=normalized_email
        ).exists():
            raise serializers.ValidationError(
                "A customer with this email already exists"
            )
        return normalized_email

    def create(self, validated_data):
        return Customer.objects.create(**validated_data)


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'customer_number', 'customer_type', 'first_name', 'last_name',
                  'email', 'phone_number', 'country_code', 'status', 'created_at', 'updated_at']
