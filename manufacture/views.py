from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Facility, Plant, ProcessFlow, Made
from .serializers import FacilitySerializer, PlantSerializer, ProcessFlowSerializer, MadeSerializer
from django.contrib.auth.models import AnonymousUser



class FacilityViewSet(viewsets.ViewSet):
    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_facilities = Facility.nodes.all()
        user_facilities = []
        for facility in all_facilities:
            users = facility.company_user.all()
            if user in users:
                user_facilities.append(facility)
        serializer = FacilitySerializer(user_facilities, many=True)
        return Response(serializer.data)
 
    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = FacilitySerializer(data=request.data)
        if serializer.is_valid():
            facility = serializer.create(serializer.validated_data)
            return Response(FacilitySerializer(facility).data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            facility = Facility.nodes.get(facility_id=pk)
            serializer = FacilitySerializer(facility, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing facility
                users = facility.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the facility or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this facility"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_facility = serializer.update(facility, serializer.validated_data)
                    return Response(FacilitySerializer(updated_facility).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Facility.DoesNotExist:
            return Response({"error": "Facility not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            facility = Facility.nodes.get(facility_id=pk)
            users = facility.company_user.all()
            if users:
                user = users[0]

                # Check If the authorized user is updating the facility or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this facility"}, status=status.HTTP_403_FORBIDDEN)

                facility.delete()
                return Response({"message": "Facility deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Facility.DoesNotExist:
            return Response({"error": "Facility not found"}, status=status.HTTP_404_NOT_FOUND)


class PlantViewSet(viewsets.ViewSet):
    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_plants = Plant.nodes.all()
        user_plants = []
        for plant in all_plants:
            users = plant.company_user.all()
            if user in users:
                user_plants.append(plant)
        serializer = PlantSerializer(user_plants, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = PlantSerializer(data=request.data)
        if serializer.is_valid():
            plant = serializer.create(serializer.validated_data)
            return Response(PlantSerializer(plant).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            plant = Plant.nodes.get(plant_id=pk)
            serializer = PlantSerializer(plant, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing part
                users = plant.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the part or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this part"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_plant = serializer.update(plant, serializer.validated_data)
                    return Response(PlantSerializer(updated_plant).data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Plant.DoesNotExist:
            return Response({"error": "Plant not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            plant = Plant.nodes.get(plant_id=pk)
            users = plant.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is updating the part or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this part"}, status=status.HTTP_403_FORBIDDEN)
                plant.delete()
                return Response({"message": "Facility deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except Plant.DoesNotExist:
            return Response({"error": "Plant not found"}, status=status.HTTP_404_NOT_FOUND)



class ProcessFlowViewSet(viewsets.ViewSet):
    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_process = ProcessFlow.nodes.all()
        user_process = []
        for process in all_process:
            users = process.company_user.all()
            if user in users:
                user_process.append(process)
        serializer = ProcessFlowSerializer(user_process, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = ProcessFlowSerializer(data=request.data)
        if serializer.is_valid():
            process_flow = serializer.create(serializer.validated_data)
            return Response(ProcessFlowSerializer(process_flow).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            process_flow = ProcessFlow.nodes.get(process_id=pk)
            serializer = ProcessFlowSerializer(process_flow, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing part
                users = process_flow.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the process or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this process flow"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_process_flow = serializer.update(process_flow, serializer.validated_data)
                    return Response(ProcessFlowSerializer(updated_process_flow).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ProcessFlow.DoesNotExist:
            return Response({"error": "ProcessFlow not found"}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            process_flow = ProcessFlow.nodes.get(process_id=pk)
            serializer = ProcessFlowSerializer(process_flow, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing part
                users = process_flow.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the process or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this process flow"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_process_flow = serializer.update(process_flow, serializer.validated_data)
                    return Response(ProcessFlowSerializer(updated_process_flow).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ProcessFlow.DoesNotExist:
            return Response({"error": "ProcessFlow not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            process_flow = ProcessFlow.nodes.get(process_id=pk)
            users = process_flow.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is deleting the process or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this process flow"}, status=status.HTTP_403_FORBIDDEN)
                process_flow.delete()
                return Response({"message": "ProcessFlow deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except ProcessFlow.DoesNotExist:
            return Response({"error": "ProcessFlow not found"}, status=status.HTTP_404_NOT_FOUND)



class MadeViewSet(viewsets.ViewSet):
    def list(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user=request.user
        all_mades = Made.nodes.all()
        user_made = []
        for made in all_mades:
            users = made.company_user.all()
            if user in users:
                user_made.append(made)
        serializer = MadeSerializer(user_made, many=True)
        return Response(serializer.data)

    def create(self, request):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        user = request.user  # Get the current user from the request
        user_id = user.user_id  # Get the user_id from the user object
        request.data['user_id'] = user_id  # Add user_id to request.data

        serializer = MadeSerializer(data=request.data)
        if serializer.is_valid():
            made = serializer.create(serializer.validated_data)
            return Response(MadeSerializer(made).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            made = Made.nodes.get(made_id=pk)
            serializer = MadeSerializer(made, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing part
                users = made.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the made or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update the made"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_made = serializer.update(made, serializer.validated_data)
                    return Response(MadeSerializer(updated_made).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Made.DoesNotExist:
            return Response({"error": "Made item not found"}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        print("data", request.data)
        try:
            made = Made.nodes.get(made_id=pk)
            serializer = MadeSerializer(made, data=request.data, partial=True)

            if serializer.is_valid():
                # Access company_user from the existing made
                users = made.company_user.all()
                if users:
                    user = users[0]
                    # Check If the authorized user is updating the made or not?
                    if user.user_id != request.user.user_id:
                        return Response({"error": "Unauthorized to update this made"}, status=status.HTTP_403_FORBIDDEN)
                    # Updating the data
                    updated_made = serializer.update(made, serializer.validated_data)
                    return Response(MadeSerializer(updated_made).data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Made.DoesNotExist:
            return Response({"error": "Made item not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None):
        if isinstance(request.user, AnonymousUser):
            return Response({"error": "Unauthorized User"}, status=status.HTTP_403_FORBIDDEN)
        try:
            made = Made.nodes.get(made_id=pk)
            users = made.company_user.all()
            if users:
                user = users[0]
                # Check If the authorized user is deleting the made or not?
                if user.user_id != request.user.user_id:
                    return Response({"error": "Unauthorized to delete this made"}, status=status.HTTP_403_FORBIDDEN)
                made.delete()
                return Response({"message": "Made deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
            else:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        except Made.DoesNotExist:
            return Response({"error": "Made item not found"}, status=status.HTTP_404_NOT_FOUND)
    
