from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Group, Assembly, ShippingPerformance
from .serializers import GroupSerializer, AssemblySerializer, ShippingPerformanceSerializer
from django.contrib.auth.models import AnonymousUser

class GroupViewSet(viewsets.ViewSet):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_groupss = Group.nodes.all()
        user_groups = []
        for group in all_groupss:
            users = group.company_user.all()
            if user in users:
                user_groups.append(group)
        serializer = GroupSerializer(user_groups, many=True)
        return Response(serializer.data)

    def create(self, request):

        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = GroupSerializer(data=request.data)
        if serializer.is_valid():
            group = serializer.create(serializer.validated_data)
            return Response(GroupSerializer(group).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def update(self, request, pk=None):
        
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            group = Group.nodes.get(group_id=pk)
            serializer = GroupSerializer(group, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Group
                users = group.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Group or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Group"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_group = serializer.update(group, serializer.validated_data)
                    return Response(GroupSerializer(updated_group).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Group.DoesNotExist:
            return Response({"error": "Group not found"}, status=status.HTTP_404_NOT_FOUND)
        

    def partial_update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            group = Group.nodes.get(group_id=pk)
            serializer = GroupSerializer(group, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing group
                users = group.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the group or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this group"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_group = serializer.update(group, serializer.validated_data)
                    return Response(GroupSerializer(updated_group).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Group.DoesNotExist:
            return Response({"error": "Group not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            group = Group.nodes.get(group_id=pk)
            users = group.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the group or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this group"}, status=status.HTTP_403_FORBIDDEN)
                group.delete()
                return Response({"message": "Group deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except Group.DoesNotExist:
            return Response({"error": "Group not found"}, status=status.HTTP_404_NOT_FOUND)


class AssemblyViewSet(viewsets.ViewSet):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_assemblies = Assembly.nodes.all()
        user_assembly = []
        for assembly in all_assemblies:
            users = assembly.company_user.all()
            if user in users:
                user_assembly.append(assembly)
        serializer = AssemblySerializer(user_assembly, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = AssemblySerializer(data=request.data)
        if serializer.is_valid():
            assembly = serializer.create(serializer.validated_data)
            return Response(AssemblySerializer(assembly).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            assembly = Assembly.nodes.get(assembly_id=pk)
            serializer = AssemblySerializer(assembly, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing assembly
                users = assembly.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the assembly or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Assembly"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_assembly = serializer.update(assembly, serializer.validated_data)
                    return Response(AssemblySerializer(updated_assembly).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Assembly.DoesNotExist:
            return Response({"error": "Assembly not found"}, status=status.HTTP_404_NOT_FOUND)

    def partial_update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            assembly = Assembly.nodes.get(assembly_id=pk)
            serializer = AssemblySerializer(assembly, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing assembly
                users = assembly.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the assembly or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Assembly"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_assembly = serializer.update(assembly, serializer.validated_data)
                    return Response(AssemblySerializer(updated_assembly).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Assembly.DoesNotExist:
            return Response({"error": "Assembly not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            assembly = Assembly.nodes.get(assembly_id=pk)
            users = assembly.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the Assembly or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this Assembly"}, status=status.HTTP_403_FORBIDDEN)
                assembly.delete()
                return Response({"message": "Assembly deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except Assembly.DoesNotExist:
            return Response({"error": "Assembly not found"}, status=status.HTTP_404_NOT_FOUND)


class ShippingPerformanceViewSet(viewsets.ViewSet):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']

    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_shipping = ShippingPerformance.nodes.all()
        user_shipping = []
        for assembly in all_shipping:
            users = assembly.company_user.all()
            if user in users:
                user_shipping.append(assembly)
        serializer = ShippingPerformanceSerializer(user_shipping, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = ShippingPerformanceSerializer(data=request.data)
        if serializer.is_valid():
            shipping = serializer.create(serializer.validated_data)
            return Response(ShippingPerformanceSerializer(shipping).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            shipping = ShippingPerformance.nodes.get(order_id=pk)
            serializer = ShippingPerformanceSerializer(shipping, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Shipping Performance
                users = shipping.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Shipping Performance or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Shipping Performance"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_shipping = serializer.update(shipping, serializer.validated_data)
                    return Response(ShippingPerformanceSerializer(updated_shipping).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ShippingPerformance.DoesNotExist:
            return Response({"error": "Shipping Performance not found"}, status=status.HTTP_404_NOT_FOUND)

    def partial_update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            shipping = ShippingPerformance.nodes.get(order_id=pk)
            serializer = ShippingPerformanceSerializer(shipping, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing Shipping Performance
                users = shipping.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the Shipping Performance or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this Assembly"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_shipping = serializer.update(shipping, serializer.validated_data)
                    return Response(ShippingPerformanceSerializer(updated_shipping).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ShippingPerformance.DoesNotExist:
            return Response({"error": "Shipping Performance not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            shipping = ShippingPerformance.nodes.get(order_id=pk)
            users = shipping.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the Shipping Performance or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this Shipping Performance"}, status=status.HTTP_403_FORBIDDEN)
                shipping.delete()
                return Response({"message": "Shipping Performance deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except ShippingPerformance.DoesNotExist:
            return Response({"error": "Shipping Performance not found"}, status=status.HTTP_404_NOT_FOUND)
