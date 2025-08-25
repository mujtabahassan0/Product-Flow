from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import OrderPromDate, Sales
from .serializers import OrderPromDateSerializer, SalesSerializer
from django.contrib.auth.models import AnonymousUser

class OrderPromDateViewSet(viewsets.ViewSet):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_order = OrderPromDate.nodes.all()
        user_order = []
        for order in all_order:
            users = order.company_user.all()
            if user in users:
                user_order.append(order)
        serializer = OrderPromDateSerializer(user_order, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = OrderPromDateSerializer(data=request.data)
        if serializer.is_valid():
            order = serializer.create(serializer.validated_data)
            return Response(OrderPromDateSerializer(order).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            order = OrderPromDate.nodes.get(order_id=pk)
            serializer = OrderPromDateSerializer(order, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Order
                users = order.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Order or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Order"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_order = serializer.update(order, serializer.validated_data)
                    return Response(OrderPromDateSerializer(updated_order).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except OrderPromDate.DoesNotExist:
            return Response({"error": "Order not found or you are unauthorized to update this order"}, status=status.HTTP_404_NOT_FOUND)

    def partial_update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            order = OrderPromDate.nodes.get(order_id=pk)
            serializer = OrderPromDateSerializer(order, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Order
                users = order.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Order or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Order"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_order = serializer.update(order, serializer.validated_data)
                    return Response(OrderPromDateSerializer(updated_order).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        except OrderPromDate.DoesNotExist:
            return Response({"error": "Order not found or you are unauthorized to update this order"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            order = OrderPromDate.nodes.get(order_id=pk)
            users = order.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the order or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this order"}, status=status.HTTP_403_FORBIDDEN)
                order.delete()
                return Response({"message": "Order deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except OrderPromDate.DoesNotExist:
            return Response({"error": "Order not found or you are unauthorized to delete this order"}, status=status.HTTP_404_NOT_FOUND)


class SalesViewSet(viewsets.ViewSet):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_sales = Sales.nodes.all()
        user_sales = [] 
        for order in all_sales:
            users = order.company_user.all()
            if user in users:
                user_sales.append(order)
        serializer = SalesSerializer(user_sales, many=True)
        return Response(serializer.data)
 
    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = SalesSerializer(data=request.data)
        if serializer.is_valid():
            sale = serializer.create(serializer.validated_data)
            return Response(SalesSerializer(sale).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            order = Sales.nodes.get(sales_id=pk)
            serializer = SalesSerializer(order, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Order
                users = order.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Sale or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Sale"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_sales = serializer.update(order, serializer.validated_data)
                    return Response(SalesSerializer(updated_sales).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Sales.DoesNotExist:
            return Response({"error": "Sale not found"}, status=status.HTTP_404_NOT_FOUND)

    def partial_update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            order = Sales.nodes.get(sales_id=pk)
            serializer = SalesSerializer(order, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Order
                users = order.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Sale or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Sale"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_sales = serializer.update(order, serializer.validated_data)
                    return Response(SalesSerializer(updated_sales).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Sales.DoesNotExist:
            return Response({"error": "Sale not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            order = Sales.nodes.get(sales_id=pk)
            users = order.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the sale or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this Sale"}, status=status.HTTP_403_FORBIDDEN)
                order.delete()
                return Response({"message": "Sale deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except Sales.DoesNotExist:
            return Response({"error": "Sale not found"}, status=status.HTTP_404_NOT_FOUND)