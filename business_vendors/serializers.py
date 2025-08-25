from rest_framework import serializers
from .models import Customer, Dealers, Supplier
from account.models import CustomUser

class CustomerSerializer(serializers.Serializer):
    customer_id = serializers.CharField(read_only=True)
    customer_name = serializers.CharField(max_length=255)
    loc_customer_lat = serializers.FloatField()
    loc_customer_long = serializers.FloatField()
    customer_country = serializers.CharField(max_length=255)
    customer_state = serializers.CharField(max_length=255)
    customer_city = serializers.CharField(max_length=255)
    customer_continent = serializers.CharField(max_length=255)

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    
    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None

    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        customer = Customer(**validated_data).save()  # Create the Customer node
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                customer.company_user.connect(user)  # Connect the Customer to the CustomUser
            except Customer.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return customer

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class DealersSerializer(serializers.Serializer):
    dealer_id = serializers.CharField(read_only=True)
    dealer_name = serializers.CharField(max_length=255)
    loc_dealer_lat = serializers.FloatField()
    loc_dealer_long = serializers.FloatField()
    dealer_country = serializers.CharField(max_length=255)
    dealer_state = serializers.CharField(max_length=255)
    dealer_city = serializers.CharField(max_length=255)
    dealer_continent = serializers.CharField(max_length=255)

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None

    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        dealer = Dealers(**validated_data).save()  # Create the Dealer node
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                dealer.company_user.connect(user)  # Connect the dealer to the CustomUser
            except Dealers.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return dealer

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class SupplierSerializer(serializers.Serializer):
    supplier_id = serializers.CharField(read_only=True)
    supplier_name = serializers.CharField(max_length=255)
    supplier_country = serializers.CharField(max_length=255)
    supplier_state = serializers.CharField(max_length=255)
    supplier_city = serializers.CharField(max_length=255)
    supplier_continent = serializers.CharField(max_length=255)
    loc_supplier_lat = serializers.FloatField()
    loc_supplier_long = serializers.FloatField()
    total_onhand = serializers.IntegerField()
    vmi_onhand = serializers.IntegerField()
    intransit_qty = serializers.IntegerField()
    transit_time_wk = serializers.IntegerField()
    wip_onhand = serializers.IntegerField()


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    
    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        supplier = Supplier(**validated_data).save()  # Create the Supplier node
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                supplier.company_user.connect(user)  # Connect the supplier to the CustomUser
            except CustomUser.DoesNotExist:
                raise serializers.ValidationError({"user_id": f"User with id {user_id} does not exist."})

        return supplier    

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance