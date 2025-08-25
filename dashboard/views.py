from rest_framework import viewsets, status
from rest_framework.response import Response
from django.contrib.auth.models import AnonymousUser
from business_vendors.models import Customer, Dealers, Supplier
from manufacture.models import Facility, Plant
from manufacture.serializers import *
from .serializers import *

"""

I AM USING MINI SERIALIZERS CREATED TO SHOW JUST THE REQUIRED 4 FILEDS IN RESPONSE
IN CASE IF YOU WANT TO SHOW ALL THE DATA IN RESPONSE, YOU CAN USE THE ORIGINAL SERIALIZERS
FOR EXAMPLE, IN CASE OF CUSTOMER, YOU CAN USE:
CustomerSerializer INSTEAD OF CustomerMiniSerializer

"""

# Viewset to list Dealers, Suppliers, Customers, Plants and facilities realted to logged in user.
class Dashboard(viewsets.ViewSet):

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)

        user_customers = []
        user_dealers = []
        user_suppliers = []
        user_plants = []
        user_facilities = []


        # Getting customers realted to the logged in profile
        for customer in Customer.nodes.all():
            for u in customer.company_user.all():
                if u.user_id == request.user.user_id:
                    user_customers.append(CustomerMiniSerializer(customer).data)
                    break
        
        # Getting dealers realted to the logged in profile
        for dealer in Dealers.nodes.all():
            for u in dealer.company_user.all():
                if u.user_id == request.user.user_id:
                    user_dealers.append(DealerMiniSerializer(dealer).data)
                    break

        # Getting Suppliers realted to the logged in profile
        for supplier in Supplier.nodes.all():
            for s in supplier.company_user.all():
                if s.user_id == request.user.user_id:
                    user_suppliers.append(SupplierMiniSerializer(supplier).data)
                    break

        # Getting Plants related to the logged in Profile
        for plant in Plant.nodes.all():
            for p in plant.company_user.all():
                if p.user_id == request.user.user_id:
                    user_plants.append(PlantMiniSerializer(plant).data)
                    break

        # Getting Facility realted to the logged in Profile
        for facility in Facility.nodes.all():
            for f in facility.company_user.all():
                if f.user_id == request.user.user_id:
                    user_facilities.append(FacilityMiniSerializer(facility).data)
                    break

        return Response({
            "customers": {
                "count": len(user_customers),
                "data": user_customers
            },
            "dealers": {
                "count": len(user_dealers),
                "data": user_dealers
            },
            "plants": {
                "count": len(user_plants),
                "data": user_plants
            },
            "facilities": {
                "count": len(user_facilities),
                "data": user_facilities
            },
            "suppliers": {
                "count": len(user_suppliers),
                "data": user_suppliers
            }
        }, status=status.HTTP_200_OK)


