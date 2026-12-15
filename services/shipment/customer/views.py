from django.shortcuts import render
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_400_BAD_REQUEST
from .serializers import CreateCustomerSerializer, CustomerSerializer
from .models import Customer
# Create your views here.


@api_view(["GET"])
def health_cheak_view(request):
    return Response({"status": HTTP_200_OK, "service": "shipment-service"})


@api_view(["GET", "POST"])
@parser_classes([JSONParser])
def customer_view(request):
    if request.method == 'POST':
        serializer = CreateCustomerSerializer(data=request.data)
        if serializer.is_valid():
            customer = serializer.save()
            response_serializer = CustomerSerializer(customer)
            return Response(response_serializer.data, status=HTTP_201_CREATED)
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

    if request.method == 'GET':
        customers = Customer.objects.all()
        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data, status=HTTP_200_OK)
