from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Part, PartTransaction, MaterialFlow, InventorySpend
from .serializers import PartSerializer, PartTransactionSerializer, MaterialFlowSerializer, InventorySpendSerializer, ListPartTransactionSerializer
from account.models import CustomUser
from django.contrib.auth.models import AnonymousUser


class PartViewSet(viewsets.ViewSet):
    allowed_methods = ['GET', 'POST', 'PUT', 'PATCH', 'DELETE']
    
    def list(self, request):
        user=request.user
        print("user", user)
        all_parts = Part.nodes.all()
        print("all parts", all_parts)

        selected_user = CustomUser.nodes.get(user_id=user.user_id)
        print("selected user", selected_user)
        user_parts = []
        for part in all_parts:
            users = part.company_user.all()
            if user in users:
                user_parts.append(part)

        if user_parts:
            serializer = PartSerializer(user_parts, many=True)
            return Response(serializer.data)
        else:
            return Response({"message": "No Part added by the user"}, status=status.HTTP_404_NOT_FOUND)


    def create(self, request):
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data
        print("request.data", request.data)  # Debug: Check if user_id is being added

        serializer = PartSerializer(data=request.data)

        if serializer.is_valid():
            part = serializer.create(serializer.validated_data)  # Create part
            return Response(PartSerializer(part).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def update(self, request, pk=None):
        try:
            part = Part.nodes.get(part_number=pk)
            serializer = PartSerializer(part, data=request.data, partial=True)
            
            if serializer.is_valid():
                # Access company_user from the existing part
                users = part.company_user.all()
                if users:
                    user = users[0]

                    # Check If the authorized user is updating the part or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this part"}, status=status.HTTP_403_FORBIDDEN)

                # Updating the data
                updated_part = serializer.update(part, serializer.validated_data)
                return Response(PartSerializer(updated_part).data)

        except Part.DoesNotExist:
            return Response({"error": "Part not found"}, status=status.HTTP_404_NOT_FOUND)


    def destroy(self, request, pk=None):
        try:
            part = Part.nodes.get(part_number=pk)
            users = part.company_user.all()
            if users:
                user = users[0]

                # Check If the authorized user is updating the part or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this part"}, status=status.HTTP_403_FORBIDDEN)

            part.delete()
            return Response({"message": "Part deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Part.DoesNotExist:
            return Response({"error": "Part not found"}, status=status.HTTP_404_NOT_FOUND)


class PartTransactionViewSet(viewsets.ViewSet):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']
    
    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)

        user = request.user
        all_transactions = PartTransaction.nodes.all()
        user_material = []

        for transaction in all_transactions:
            users = transaction.company_user.all()
            if user in users:
                user_material.append(transaction)

        serializer = ListPartTransactionSerializer(user_material, many=True)  
        return Response({"details": serializer.data}, status=status.HTTP_200_OK)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = PartTransactionSerializer(data=request.data)
        if serializer.is_valid():
            transaction = serializer.create(serializer.validated_data)
            return Response(PartTransactionSerializer(transaction).data, status=status.HTTP_201_CREATED)
        return Response({"details": "Validation failed", "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def partial_update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            transaction = PartTransaction.nodes.get(transaction_id=pk)
            serializer = PartTransactionSerializer(transaction, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing transaction
                users = transaction.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the transaction or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this transaction"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_transaction = serializer.update(transaction, serializer.validated_data)
                    return Response(PartTransactionSerializer(updated_transaction).data, status=status.HTTP_200_OK)
                
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except PartTransaction.DoesNotExist:
            return Response({"error": "Transaction not found"}, status=status.HTTP_404_NOT_FOUND)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            transaction = PartTransaction.nodes.get(transaction_id=pk)
            serializer = PartTransactionSerializer(transaction, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing transaction
                users = transaction.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the transaction or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this transaction"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_transaction = serializer.update(transaction, serializer.validated_data)
                    return Response(PartTransactionSerializer(updated_transaction).data, status=status.HTTP_200_OK)
                
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except PartTransaction.DoesNotExist:
            return Response({"error": "Transaction not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            transaction = PartTransaction.nodes.get(transaction_id=pk)
            users = transaction.company_user.all()
            if users:
                user = users[0]
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this Transaction"}, status=status.HTTP_403_FORBIDDEN)
            transaction.delete()
            return Response({"message": "Transaction deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

        except PartTransaction.DoesNotExist:
            return Response({"error": "Transaction not found"}, status=status.HTTP_404_NOT_FOUND)


class MaterialFlowViewSet(viewsets.ViewSet):
    allowed_methods = ['GET', 'POST', 'PUT', 'PATCH', 'DELETE']
    
    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_material = MaterialFlow.nodes.all()
        user_material = []
        for material in all_material:
            users = material.company_user.all()
            if user in users:
                user_material.append(material)
        print("User transactions", user_material)
        serializer = MaterialFlowSerializer(user_material, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = MaterialFlowSerializer(data=request.data)
        if serializer.is_valid():
            material = serializer.create(serializer.validated_data)
            return Response(MaterialFlowSerializer(material).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            material = MaterialFlow.nodes.get(material_id=pk)
            serializer = MaterialFlowSerializer(material, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Material
                users = material.company_user.all()
                print("=====users====", users)
                if users:
                    user = users[0]
                    print("=====users 0====", user)

                    # Check If the authorized user is updating the Material or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Material"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_material = serializer.update(material, serializer.validated_data)
                    return Response(MaterialFlowSerializer(updated_material).data, status=status.HTTP_200_OK)
                
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except MaterialFlow.DoesNotExist:
            return Response({"error": "Material Flow not found"}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk=None):
        try:
            material = MaterialFlow.nodes.get(material_id=pk)
            serializer = MaterialFlowSerializer(material, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Material
                users = material.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Material or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Material"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_material = serializer.update(material, serializer.validated_data)
                    return Response(MaterialFlowSerializer(updated_material).data, status=status.HTTP_200_OK)
                
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except MaterialFlow.DoesNotExist:
            return Response({"error": "Material Flow not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            material = MaterialFlow.nodes.get(material_id=pk)
            users = material.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the material or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this Material"}, status=status.HTTP_403_FORBIDDEN)
            material.delete()
            return Response({"message": "Material Flow deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except MaterialFlow.DoesNotExist:
            return Response({"error": "Material Flow not found"}, status=status.HTTP_404_NOT_FOUND)


class InventorySpendViewSet(viewsets.ViewSet):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']
     
    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_inventory = InventorySpend.nodes.all()
        user_inventory = []
        for inventory in all_inventory:
            users = inventory.company_user.all()
            if user in users:
                user_inventory.append(inventory)
        serializer = InventorySpendSerializer(user_inventory, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = InventorySpendSerializer(data=request.data)
        if serializer.is_valid():
            inventory = serializer.create(serializer.validated_data)
            return Response(InventorySpendSerializer(inventory).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def partial_update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            inventory = InventorySpend.nodes.get(inventory_id=pk)
            serializer = InventorySpendSerializer(inventory, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing inventory
                users = inventory.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the inventory or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this inventory"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_inventory = serializer.update(inventory, serializer.validated_data)
                    return Response(InventorySpendSerializer(updated_inventory).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except InventorySpend.DoesNotExist:
            return Response({"error": "Inventory Spend not found"}, status=status.HTTP_404_NOT_FOUND)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            inventory = InventorySpend.nodes.get(inventory_id=pk)
            serializer = InventorySpendSerializer(inventory, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing inventory
                users = inventory.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Inventory or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Inventory"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_inventory = serializer.update(inventory, serializer.validated_data)
                    return Response(InventorySpendSerializer(updated_inventory).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except InventorySpend.DoesNotExist:
            return Response({"error": "Inventory Spend not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            inventory = InventorySpend.nodes.get(inventory_id=pk)
            users = inventory.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the inventory or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this inventory"}, status=status.HTTP_403_FORBIDDEN)
                inventory.delete()
                return Response({"message": "inventory deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except InventorySpend.DoesNotExist:
            return Response({"error": "Inventory Spend not found"}, status=status.HTTP_404_NOT_FOUND)
    
