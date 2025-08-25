from rest_framework import serializers
from .models import Group, Assembly, ShippingPerformance
from manufacture.models import Facility
from account.models import CustomUser


class GroupSerializer(serializers.Serializer):
    group_id = serializers.CharField(read_only=True)
    group_name = serializers.CharField(required=True)


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None

    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        group = Group(**validated_data).save()  # Create the group node
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                group.company_user.connect(user)  # Connect the group to the CustomUser
                print("Part connected to user:", group)  # Debug: Confirm connection
            except Group.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return group   

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class AssemblySerializer(serializers.Serializer):
    assembly_id = serializers.CharField(read_only=True)
    assembly_name = serializers.CharField(required=True)
    group = serializers.CharField(write_only=True, required=False)


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    

    def create(self, validated_data):
        group_id = validated_data.pop('group', None)
        assembly = Assembly(**validated_data)
        assembly.save()

        if group_id:
            try:
                group = Group.nodes.get(group_id=group_id)
                assembly.group.connect(group)
            except Group.DoesNotExist:
                raise serializers.ValidationError({"group": "Invalid group ID."})
            
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        assembly.group.connect(group)  
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                assembly.company_user.connect(user)  # Connect the Processflow  to the CustomUser
                print("Part connected to user:", assembly)  # Debug: Confirm connection
            except Assembly.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return assembly

    def update(self, instance, validated_data):
        group_id = validated_data.pop('group', None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Update group relationship if provided
        if group_id:
            try:
                group = Group.nodes.get(group_id=group_id)
                instance.group.disconnect_all()
                instance.group.connect(group)
            except Group.DoesNotExist:
                raise serializers.ValidationError({"group": "Invalid group ID."})

        instance.save()
        return instance


class ShippingPerformanceSerializer(serializers.Serializer):
    order_id = serializers.CharField(read_only=True)
    order_date = serializers.DateField(required=True)
    order_ship = serializers.DateField(required=True)
    quantity_ship = serializers.IntegerField(required=True)
    facility = serializers.CharField(write_only=True, required=False)


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    
    def create(self, validated_data):
        facility_id = validated_data.pop('facility', None)
        shipping_performance = ShippingPerformance(**validated_data)
        shipping_performance.save()

        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                shipping_performance.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})
            
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        shipping_performance.facility.connect(facility)  
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                shipping_performance.company_user.connect(user)  # Connect the Processflow  to the CustomUser
                print("Part connected to user:", shipping_performance)  # Debug: Confirm connection
            except Assembly.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return shipping_performance

    def update(self, instance, validated_data):
        facility_id = validated_data.pop('facility', None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Update facility relationship if provided
        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                instance.facility.disconnect_all()
                instance.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})

        instance.save()
        return instance