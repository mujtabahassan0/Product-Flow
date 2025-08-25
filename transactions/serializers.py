from rest_framework import serializers
from .models import OrderPromDate, Sales
from business_vendors.models import Dealers
from inventory.models import Part
from account.models import CustomUser


class OrderPromDateSerializer(serializers.Serializer):
    order_id = serializers.CharField(read_only=True)
    order_date = serializers.DateField()
    order_prom_date = serializers.DateField()
    ord_ctl_no = serializers.CharField()
    partnumber = serializers.CharField(write_only=True)
    ship_to_dealer = serializers.CharField(write_only=True)
 

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    

    def create(self, validated_data):
        part_id = validated_data.pop('partnumber', None)
        dealer_id = validated_data.pop('ship_to_dealer', None)
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        
        if not part_id:
            raise serializers.ValidationError({"partnumber": "This field is required."})
        
        if not dealer_id:
            raise serializers.ValidationError({"ship_to_dealer": "This field is required."})
        
        try:
            part = Part.nodes.get(part_number=part_id)
        except Part.DoesNotExist:
            raise serializers.ValidationError({"partnumber": "Invalid part ID."})
        
        try:
            dealer = Dealers.nodes.get(dealer_id=dealer_id)
        except Dealers.DoesNotExist:
            raise serializers.ValidationError({"ship_to_dealer": "Invalid dealer ID."})
        
        
        order = OrderPromDate(**validated_data)
        order.save()
        order.partnumber.connect(part)
        order.ship_to_dealer.connect(dealer)

        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                order.company_user.connect(user)  # Connect the OrderPromDate  to the CustomUser
            except OrderPromDate.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence

        return order
    
    def update(self, instance, validated_data):
        # Handle relationships
        part_id = validated_data.pop('partnumber', None)
        dealer_id = validated_data.pop('ship_to_dealer', None)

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

        # Update dealer relationship if provided
        if dealer_id:
            try:
                dealer = Dealers.nodes.get(dealer_id=dealer_id)
                instance.ship_to_dealer.disconnect_all()
                instance.ship_to_dealer.connect(dealer)
            except Dealers.DoesNotExist:
                raise serializers.ValidationError({"ship_to_dealer": "Invalid dealer ID."})

        instance.save()
        return instance


class SalesSerializer(serializers.Serializer):
    sales_id = serializers.CharField(read_only=True)
    ser_no_pfx = serializers.CharField()
    ser_no_bdy = serializers.CharField()
    ord_ctl_no = serializers.CharField()
    area_dealer_net = serializers.FloatField()
    sale_date = serializers.DateField()
    inv_amount = serializers.FloatField()
    sales_mode = serializers.CharField()
    partnumber = serializers.CharField(write_only=True)
    dealer = serializers.CharField(write_only=True)

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None

    def create(self, validated_data):
        part_id = validated_data.pop('partnumber', None)
        dealer_id = validated_data.pop('dealer', None)
        user_id = validated_data.pop('user_id', None)  # Pop the user_id

        if not part_id:
            raise serializers.ValidationError({"partnumber": "This field is required."})
        
        if not dealer_id:
            raise serializers.ValidationError({"dealer": "This field is required."})
        
        try:
            part = Part.nodes.get(part_number=part_id)
        except Part.DoesNotExist:
            raise serializers.ValidationError({"partnumber": "Invalid part ID."})
        
        try:
            dealer = Dealers.nodes.get(dealer_id=dealer_id)
        except Dealers.DoesNotExist:
            raise serializers.ValidationError({"dealer": "Invalid dealer ID."})
        
        sale = Sales(**validated_data)
        sale.save()
        sale.partnumber.connect(part)
        sale.dealer.connect(dealer)

        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                sale.company_user.connect(user)  # Connect the Sales  to the CustomUser
            except Sales.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence

        return sale

    def update(self, instance, validated_data):
        # Handle relationships
        part_id = validated_data.pop('partnumber', None)
        dealer_id = validated_data.pop('dealer', None)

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

        # Update dealer relationship if provided
        if dealer_id:
            try:
                dealer = Dealers.nodes.get(dealer_id=dealer_id)
                instance.dealer.disconnect_all()
                instance.dealer.connect(dealer)
            except Dealers.DoesNotExist:
                raise serializers.ValidationError({"dealer": "Invalid dealer ID."})

        instance.save()
        return instance