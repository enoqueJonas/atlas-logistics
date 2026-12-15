from django.db import models, transaction
from django.db.models.functions import Lower
import uuid

# Create your models here.


class Customer(models.Model):
    """
        Model for customers
    """

    class Type(models.TextChoices):
        INDIVIDUAL = "INDIVIDUAL", "Individual"

    class CountryCode(models.TextChoices):
        MZ = "MZ", "Mozambique"
        SZ = "SZ", "Eswatini"
        ZA = "ZA", "South Africa"

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        INACTIVE = "INACTIVE", 'Inactive'

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    customer_number = models.CharField(
        max_length=12, unique=True
    )
    customer_type = models.CharField(
        max_length=25,
        choices=Type.choices,
        default=Type.INDIVIDUAL
    )
    first_name = models.CharField(
        max_length=100
    )
    last_name = models.CharField(
        max_length=100
    )
    email = models.EmailField(
        max_length=254
    )
    phone_number = models.CharField(
        max_length=20,
        blank=False
    )
    country_code = models.CharField(
        max_length=2,
        choices=CountryCode.choices,
        default=CountryCode.MZ
    )
    status = models.CharField(
        max_length=12,
        choices=Status.choices,
        default=Status.ACTIVE
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower('email'),
                name='unique_lower_case_customer_email',
                violation_error_message='A customer with this email already exists!'
            )
        ]

    def save(self, *args, **kwargs):
        with transaction.atomic():
            if not self.customer_number:
                last_obj = (
                    Customer.objects.select_for_update()
                    .order_by('-customer_number')
                    .first()
                )
                if last_obj and last_obj.customer_number:
                    last_number = int(last_obj.customer_number.split('-')[1])
                    next_number = last_number + 1
                else:
                    next_number = 1

                self.customer_number = f"CUS-{next_number:08d}"
            super().save(*args, **kwargs)
