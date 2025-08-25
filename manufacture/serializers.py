from rest_framework import serializers
from .models import Facility, Plant, ProcessFlow, Made
from inventory.models import Part 
from account.models import CustomUser

class FacilitySerializer(serializers.Serializer):
    facility_id = serializers.CharField(read_only=True)
    facility_name = serializers.CharField(max_length=255)
    loc_facility_lat = serializers.FloatField()
    loc_facility_long = serializers.FloatField()
    facility_country = serializers.CharField(max_length=255)
    facility_continent = serializers.CharField(max_length=255)


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    
    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        facility = Facility(**validated_data).save()  # Create the Facility node
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                facility.company_user.connect(user)  # Connect the facility to the CustomUser
                print("Part connected to user:", facility)  # Debug: Confirm connection
            except Facility.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return facility   

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class PlantSerializer(serializers.Serializer):
    plant_id = serializers.CharField(read_only=True)
    plant_name = serializers.CharField(max_length=255)
    loc_plant_lat = serializers.FloatField()
    loc_plant_long = serializers.FloatField()
    plant_country = serializers.CharField(max_length=255)
    plant_state = serializers.CharField(max_length=255)
    plant_city = serializers.CharField(max_length=255)
    plant_continent = serializers.CharField(max_length=255)

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    
    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        plant = Plant(**validated_data).save()  # Create the Plant node
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                plant.company_user.connect(user)  # Connect the plant to the CustomUser
                print("Part connected to user:", plant)  # Debug: Confirm connection
            except Plant.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return plant   


    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance



class ProcessFlowSerializer(serializers.Serializer):
    process_id = serializers.CharField(read_only=True)
    ship_source = serializers.CharField(max_length=255)
    mkt_org = serializers.CharField(max_length=255)
    line_no = serializers.IntegerField()
    eff_date = serializers.DateField()
    non_eff_date = serializers.DateField(required=False, allow_null=True)
    ord_frez_ltm = serializers.IntegerField()
    min_ltm = serializers.IntegerField()
    max_ltm = serializers.IntegerField()
    ltm_unit = serializers.CharField(max_length=50)
    mng_dist_ind = serializers.CharField(max_length=50)
    partnumber = serializers.CharField(write_only=True)  

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None


    def create(self, validated_data):
        part_id = validated_data.pop('partnumber', None)
        if not part_id:
            raise serializers.ValidationError({"partnumber": "This field is required."})
        
        try:
            part = Part.nodes.get(part_number=part_id)
        except Part.DoesNotExist:
            raise serializers.ValidationError({"partnumber": "Invalid part ID."})
        
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        process_flow = ProcessFlow(**validated_data)
        process_flow.save()
        process_flow.partnumber.connect(part)  
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                process_flow.company_user.connect(user)  # Connect the Processflow  to the CustomUser
                print("Part connected to user:", process_flow)  # Debug: Confirm connection
            except Plant.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return process_flow
    


    def update(self, instance, validated_data):
        # Handle part relationship
        part_id = validated_data.pop('partnumber', None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Update part relationship if provided
        if part_id:
            try:
                part = Part.nodes.get(part_number=part_id)
                instance.partnumber.disconnect_all()
                instance.partnumber.connect(part)
            except Part.DoesNotExist:
                raise serializers.ValidationError({"partnumber": "Invalid part ID."})

        instance.save()
        return instance


class MadeSerializer(serializers.Serializer):
    made_id = serializers.CharField(read_only=True)
    date_order_received = serializers.DateField()
    date_order_made = serializers.DateField()
    date_order_shipped = serializers.DateField()
    partmade_cost = serializers.FloatField()
    partnumber = serializers.CharField(write_only=True) 

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None

    def create(self, validated_data):
        part_id = validated_data.pop('partnumber', None)
        if not part_id:
            raise serializers.ValidationError({"partnumber": "This field is required."})
        
        try:
            part = Part.nodes.get(part_number=part_id)
        except Part.DoesNotExist:
            raise serializers.ValidationError({"partnumber": "Invalid part ID."})
        
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        made = Made(**validated_data)
        made.save()
        made.partnumber.connect(part)  
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                made.company_user.connect(user)  # Connect the Processflow  to the CustomUser
                print("Part connected to user:", made)  # Debug: Confirm connection
            except Plant.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return made
    
    def update(self, instance, validated_data):

        
        # Handle part relationship
        part_id = validated_data.pop('partnumber', None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Update part relationship if provided
        if part_id:
            try:
                part = Part.nodes.get(part_number=part_id)
                instance.partnumber.disconnect_all()
                instance.partnumber.connect(part)
            except Part.DoesNotExist:
                raise serializers.ValidationError({"partnumber": "Invalid part ID."})

        instance.save()
        return instance
