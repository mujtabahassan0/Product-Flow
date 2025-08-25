from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Customer, Dealers, Supplier
from .serializers import CustomerSerializer, DealersSerializer, SupplierSerializer
from django.contrib.auth.models import AnonymousUser


class CustomerViewSet(viewsets.ViewSet):

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_customers = Customer.nodes.all()
        user_customers = []
        for customer in all_customers:
            users = customer.company_user.all()
            if user in users:
                user_customers.append(customer)

        serializer = CustomerSerializer(user_customers, many=True)
        return Response(serializer.data)
 
    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            customer = serializer.create(serializer.validated_data)
            return Response(CustomerSerializer(customer).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            customer = Customer.nodes.get(customer_id=pk)
            serializer = CustomerSerializer(customer, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing part
                users = customer.company_user.all()
                if users:
                    user = users[0]

                    # Check If the authorized user is updating the customer or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this customer"}, status=status.HTTP_403_FORBIDDEN)

                    # Updating the data
                    updated_customer = serializer.update(customer, serializer.validated_data)
                    return Response(CustomerSerializer(updated_customer).data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Customer.DoesNotExist:
            return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            customer = Customer.nodes.get(customer_id=pk)
            users = customer.company_user.all()
            if users:
                user = users[0]

                # Check If the authorized user is updating the customer or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this customer"}, status=status.HTTP_403_FORBIDDEN)

            customer.delete()
            return Response({"message": "Customer deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Customer.DoesNotExist:
            return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)


class DealersViewSet(viewsets.ViewSet):

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user
        all_dealers = Dealers.nodes.all()
        user_customers = []
        for dealer in all_dealers:
            users = dealer.company_user.all()
            if user in users:
                user_customers.append(dealer)
        serializer = DealersSerializer(user_customers, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data
        serializer = DealersSerializer(data=request.data)
        if serializer.is_valid():
            dealer = serializer.create(serializer.validated_data)
            return Response(DealersSerializer(dealer).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            dealer = Dealers.nodes.get(dealer_id=pk)
            print("dealer id", pk)
            serializer = DealersSerializer(dealer, data=request.data, partial=True)
            if serializer.is_valid():
                # Access company_user from the existing dealer
                users = dealer.company_user.all()
                if users:
                    user = users[0]

                    # Check If the authorized user is updating the dealer or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this dealer"}, status=status.HTTP_403_FORBIDDEN)

                    # Updating the data
                    updated_customer = serializer.update(dealer, serializer.validated_data)
                    return Response(DealersSerializer(updated_customer).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        except Dealers.DoesNotExist:
            return Response({"error": "Dealer not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            dealer = Dealers.nodes.get(dealer_id=pk)
            users = dealer.company_user.all()
            if users:
                user = users[0]

                # Check If the authorized user is updating the dealer or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this dealer"}, status=status.HTTP_403_FORBIDDEN)

            dealer.delete()
            return Response({"message": "Dealer deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Dealers.DoesNotExist:
            return Response({"error": "Dealer not found"}, status=status.HTTP_404_NOT_FOUND)

class SupplierViewSet(viewsets.ViewSet):

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user
        all_suppliers = Supplier.nodes.all()
        user_supplier = []
        for supplier in all_suppliers:
            users = supplier.company_user.all()
            if user in users:
                user_supplier.append(supplier)
        suppliers = Supplier.nodes.all()
        serializer = SupplierSerializer(suppliers, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data
        serializer = SupplierSerializer(data=request.data)
        if serializer.is_valid():
            supplier = serializer.create(serializer.validated_data)
            return Response(SupplierSerializer(supplier).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            supplier = Supplier.nodes.get(supplier_id=pk)
            serializer = SupplierSerializer(supplier, data=request.data, partial=True)
            if serializer.is_valid():
                # Access company_user from the existing part
                users = supplier.company_user.all()
                if users:
                    user = users[0]

                    # Check If the authorized user is updating the supplier or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this supplier"}, status=status.HTTP_403_FORBIDDEN)

                    # Updating the data
                    update_supplier = serializer.update(supplier, serializer.validated_data)
                    return Response(SupplierSerializer(update_supplier).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Supplier.DoesNotExist:
            return Response({"error": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            supplier = Supplier.nodes.get(supplier_id=pk)
            users = supplier.company_user.all()
            if users:
                user = users[0]

                # Check If the authorized user is updating the supplier or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this supplier"}, status=status.HTTP_403_FORBIDDEN)
            supplier.delete()
            return Response({"message": "Supplier deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Supplier.DoesNotExist:
            return Response({"error": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND)
        
