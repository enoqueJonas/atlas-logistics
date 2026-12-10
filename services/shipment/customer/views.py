from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK
# Create your views here.


@api_view(["GET"])
def health_cheak(request):
    return Response({"status": HTTP_200_OK, "service": "shipment-service"})
