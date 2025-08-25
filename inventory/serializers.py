from rest_framework import serializers
from .models import Part, PartTransaction, MaterialFlow, InventorySpend
from business_vendors.models import Supplier, Customer
from manufacture.models import Plant, Facility
from shipping_performance.models import Assembly
from account.models import *


class PartSerializer(serializers.Serializer):
    part_number = serializers.CharField(read_only=True)
    part_name = serializers.CharField(max_length=255)
    model = serializers.CharField(max_length=255)
    part_type = serializers.CharField(max_length=255)
    code_product = serializers.CharField(max_length=255)
    code_process = serializers.CharField(max_length=255)
    pf_made_sold = serializers.CharField(max_length=255)


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)


    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None

    def create(self, validated_data):
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        print("Validated Data:", validated_data)  # Debug: Check if user_id is correctly popped

        part = Part(**validated_data).save()  # Create the Part node

        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                part.company_user.connect(user)  # Connect the Part to the CustomUser
                print("Part connected to user:", part)  # Debug: Confirm connection
            except CustomUser.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return part
    
    def update(self, instance, validated_data):
        # Update only provided fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class PartTransactionSerializer(serializers.Serializer):
    transaction_id = serializers.CharField(read_only=True)
    quantity_purchased = serializers.IntegerField(default=0)
    quantity_made = serializers.IntegerField(default=0)
    quantity_sold = serializers.IntegerField(default=0)
    
    part = serializers.CharField(write_only=True)
    supplier = serializers.CharField(write_only=True, required=False, allow_null=True)
    plant = serializers.CharField(write_only=True, required=False, allow_null=True)
    assembly = serializers.CharField(write_only=True, required=False, allow_null=True)
    customer = serializers.CharField(write_only=True, required=False, allow_null=True)
    facility = serializers.CharField(write_only=True, required=False, allow_null=True)
    
    part_id = serializers.SerializerMethodField(read_only=True)
    supplier_id = serializers.SerializerMethodField(read_only=True)
    plant_id = serializers.SerializerMethodField(read_only=True)
    assembly_id = serializers.SerializerMethodField(read_only=True)
    customer_id = serializers.SerializerMethodField(read_only=True)
    facility_id = serializers.SerializerMethodField(read_only=True)

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    
    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    
    
    def get_part_id(self, obj):
        connected_parts = list(obj.part.all())
        return connected_parts[0].part_number if connected_parts else None
    
    def get_supplier_id(self, obj):
        connected_suppliers = list(obj.supplier.all())
        return connected_suppliers[0].supplier_id if connected_suppliers else None
    
    def get_plant_id(self, obj):
        connected_plants = list(obj.plant.all())
        return connected_plants[0].plant_id if connected_plants else None
    
    def get_assembly_id(self, obj):
        connected_assemblies = list(obj.assembly.all())
        return connected_assemblies[0].assembly_id if connected_assemblies else None
    
    def get_customer_id(self, obj):
        connected_customers = list(obj.customer.all())
        return connected_customers[0].customer_id if connected_customers else None
    
    def get_facility_id(self, obj):
        connected_facilities = list(obj.facility.all())
        return connected_facilities[0].facility_id if connected_facilities else None
    
    def create(self, validated_data):
        part_id = validated_data.pop('part', None)
        supplier_id = validated_data.pop('supplier', None)
        plant_id = validated_data.pop('plant', None)
        assembly_id = validated_data.pop('assembly', None)
        customer_id = validated_data.pop('customer', None)
        facility_id = validated_data.pop('facility', None)
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        
        if not part_id:
            raise serializers.ValidationError({"part": "This field is required."})
        
        try:
            part = Part.nodes.get(part_number=part_id)
        except Part.DoesNotExist:
            raise serializers.ValidationError({"part": "Invalid part ID."})
        
        transaction = PartTransaction(**validated_data)
        transaction.save()
        transaction.part.connect(part)
        
        if supplier_id:
            try:
                supplier = Supplier.nodes.get(supplier_id=supplier_id)
                transaction.supplier.connect(supplier)
            except Supplier.DoesNotExist:
                raise serializers.ValidationError({"supplier": "Invalid supplier ID."})
        
        if plant_id:
            try:
                plant = Plant.nodes.get(plant_id=plant_id)
                transaction.plant.connect(plant)
            except Plant.DoesNotExist:
                raise serializers.ValidationError({"plant": "Invalid plant ID."})
        
        if assembly_id:
            try:
                assembly = Assembly.nodes.get(assembly_id=assembly_id)
                transaction.assembly.connect(assembly)
            except Assembly.DoesNotExist:
                raise serializers.ValidationError({"assembly": "Invalid assembly ID."})
        
        if customer_id:
            try:
                customer = Customer.nodes.get(customer_id=customer_id)
                transaction.customer.connect(customer)
            except Customer.DoesNotExist:
                raise serializers.ValidationError({"customer": "Invalid customer ID."})
        
        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                transaction.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})
            
        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                transaction.company_user.connect(user)  # Connect the transaction  to the CustomUser
            except InventorySpend.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        
        return transaction

    def update(self, instance, validated_data):
        # Handle relationships
        part_id = validated_data.pop('part', None)
        supplier_id = validated_data.pop('supplier', None)
        plant_id = validated_data.pop('plant', None)
        assembly_id = validated_data.pop('assembly', None)
        customer_id = validated_data.pop('customer', None)
        facility_id = validated_data.pop('facility', None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        # Update relationships if provided
        if part_id:
            try:
                part = Part.nodes.get(part_number=part_id)
                instance.part.disconnect_all()
                instance.part.connect(part)
            except Part.DoesNotExist:
                raise serializers.ValidationError({"part": "Invalid part ID."})

        if supplier_id:
            try:
                supplier = Supplier.nodes.get(supplier_id=supplier_id)
                instance.supplier.disconnect_all()
                instance.supplier.connect(supplier)
            except Supplier.DoesNotExist:
                raise serializers.ValidationError({"supplier": "Invalid supplier ID."})

        if plant_id:
            try:
                plant = Plant.nodes.get(plant_id=plant_id)
                instance.plant.disconnect_all()
                instance.plant.connect(plant)
            except Plant.DoesNotExist:
                raise serializers.ValidationError({"plant": "Invalid plant ID."})

        if assembly_id:
            try:
                assembly = Assembly.nodes.get(assembly_id=assembly_id)
                instance.assembly.disconnect_all()
                instance.assembly.connect(assembly)
            except Assembly.DoesNotExist:
                raise serializers.ValidationError({"assembly": "Invalid assembly ID."})

        if customer_id:
            try:
                customer = Customer.nodes.get(customer_id=customer_id)
                instance.customer.disconnect_all()
                instance.customer.connect(customer)
            except Customer.DoesNotExist:
                raise serializers.ValidationError({"customer": "Invalid customer ID."})

        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                instance.facility.disconnect_all()
                instance.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})

        instance.save()
        return instance


class ListPartTransactionSerializer(serializers.Serializer):
    transaction_id = serializers.CharField(read_only=True)
    quantity_purchased = serializers.IntegerField()
    quantity_made = serializers.IntegerField()
    quantity_sold = serializers.IntegerField()

    part_number = serializers.SerializerMethodField()
    salesmodel = serializers.SerializerMethodField()
    
    supplier = serializers.SerializerMethodField()
    locsupplier_lat = serializers.SerializerMethodField()
    locsupplier_long = serializers.SerializerMethodField()
    
    locplant_lat = serializers.SerializerMethodField()
    locplant_long = serializers.SerializerMethodField()
    
    partnumberasmmade = serializers.SerializerMethodField()
    partnumbergroup = serializers.SerializerMethodField()
    
    customer = serializers.SerializerMethodField()
    loccustomer_lat = serializers.SerializerMethodField()
    loccustomer_long = serializers.SerializerMethodField()
    
    facility = serializers.SerializerMethodField()

    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)

    
    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    
    def get_part_number(self, obj):
        connected_parts = list(obj.part.all())
        return connected_parts[0].part_name if connected_parts else None
    
    def get_salesmodel(self, obj):
        connected_parts = list(obj.part.all())
        return connected_parts[0].model if connected_parts else None
    
    def get_supplier(self, obj):
        connected_suppliers = list(obj.supplier.all())
        return connected_suppliers[0].supplier_name if connected_suppliers else None
    
    def get_locsupplier_lat(self, obj):
        connected_suppliers = list(obj.supplier.all())
        return connected_suppliers[0].loc_supplier_lat if connected_suppliers else None
    
    def get_locsupplier_long(self, obj):
        connected_suppliers = list(obj.supplier.all())
        return connected_suppliers[0].loc_supplier_long if connected_suppliers else None
    
    def get_locplant_lat(self, obj):
        connected_plants = list(obj.plant.all())
        return connected_plants[0].loc_plant_lat if connected_plants else None
    
    def get_locplant_long(self, obj):
        connected_plants = list(obj.plant.all())
        return connected_plants[0].loc_plant_long if connected_plants else None
    
    def get_partnumberasmmade(self, obj):
        connected_assemblies = list(obj.assembly.all())
        return connected_assemblies[0].assembly_name if connected_assemblies else None
    
    def get_partnumbergroup(self, obj):
        connected_assemblies = list(obj.assembly.all())
        if connected_assemblies:
            connected_groups = list(connected_assemblies[0].group.all())
            return connected_groups[0].group_name if connected_groups else None
        return None
    
    def get_customer(self, obj):
        connected_customers = list(obj.customer.all())
        return connected_customers[0].customer_name if connected_customers else None
    
    def get_loccustomer_lat(self, obj):
        connected_customers = list(obj.customer.all())
        return connected_customers[0].loc_customer_lat if connected_customers else None
    
    def get_loccustomer_long(self, obj):
        connected_customers = list(obj.customer.all())
        return connected_customers[0].loc_customer_long if connected_customers else None
    
    def get_facility(self, obj):
        connected_facilities = list(obj.facility.all())
        return connected_facilities[0].facility_name if connected_facilities else None


class MaterialFlowSerializer(serializers.Serializer):
    material_id = serializers.CharField(read_only=True)
    model_sold = serializers.CharField(max_length=100)
    part_numbers_made = serializers.CharField(max_length=100)
    part_number_group = serializers.CharField(max_length=100)
    part_numbers_sold = serializers.CharField(max_length=100)
    partnumber = serializers.CharField(write_only=True)
    supplier = serializers.CharField(write_only=True, required=False, allow_null=True)
    customer = serializers.CharField(write_only=True, required=False, allow_null=True)
    facility = serializers.CharField(write_only=True, required=False, allow_null=True)


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)


    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
 
    def create(self, validated_data):
        part_id = validated_data.pop('partnumber', None)
        supplier_id = validated_data.pop('supplier', None)
        customer_id = validated_data.pop('customer', None)
        facility_id = validated_data.pop('facility', None)
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        
        if not part_id:
            raise serializers.ValidationError({"partnumber": "This field is required."})
        
        try:
            part = Part.nodes.get(part_number=part_id)
        except Part.DoesNotExist:
            raise serializers.ValidationError({"partnumber": "Invalid part ID."})
        

        
        material_flow = MaterialFlow(**validated_data)
        material_flow.save()
        material_flow.partnumber.connect(part)
        
        if supplier_id:
            try:
                supplier = Supplier.nodes.get(supplier_id=supplier_id)
                material_flow.supplier.connect(supplier)
            except Supplier.DoesNotExist:
                raise serializers.ValidationError({"supplier": "Invalid supplier ID."})
        
        if customer_id:
            try:
                customer = Customer.nodes.get(customer_id=customer_id)
                material_flow.customer.connect(customer)
            except Customer.DoesNotExist:
                raise serializers.ValidationError({"customer": "Invalid customer ID."})
        
        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                material_flow.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})
            

        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                material_flow.company_user.connect(user)  # Connect the Sales  to the CustomUser
            except InventorySpend.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence
        
        return material_flow

    def update(self, instance, validated_data):
        # Handle relationships
        part_id = validated_data.pop('partnumber', None)
        supplier_id = validated_data.pop('supplier', None)
        customer_id = validated_data.pop('customer', None)
        facility_id = validated_data.pop('facility', None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        # Update relationships if provided
        if part_id:
            try:
                part = Part.nodes.get(part_number=part_id)
                # Disconnect existing part connections
                instance.partnumber.disconnect_all()
                instance.partnumber.connect(part)
            except Part.DoesNotExist:
                raise serializers.ValidationError({"partnumber": "Invalid part ID."})

        if supplier_id:
            try:
                supplier = Supplier.nodes.get(supplier_id=supplier_id)
                instance.supplier.disconnect_all()
                instance.supplier.connect(supplier)
            except Supplier.DoesNotExist:
                raise serializers.ValidationError({"supplier": "Invalid supplier ID."})

        if customer_id:
            try:
                customer = Customer.nodes.get(customer_id=customer_id)
                instance.customer.disconnect_all()
                instance.customer.connect(customer)
            except Customer.DoesNotExist:
                raise serializers.ValidationError({"customer": "Invalid customer ID."})

        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                instance.facility.disconnect_all()
                instance.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})

        instance.save()
        return instance


class InventorySpendSerializer(serializers.Serializer):
    inventory_id = serializers.CharField(read_only=True)
    inv_issue_date = serializers.DateField()
    po_number = serializers.CharField(max_length=100)
    price_per_part = serializers.FloatField()
    quantity = serializers.IntegerField()
    total_spend = serializers.FloatField(default=0.0)
    part = serializers.CharField(write_only=True)
    supplier = serializers.CharField(write_only=True, required=False, allow_null=True)
    facility = serializers.CharField(write_only=True, required=False, allow_null=True)


    user_id = serializers.IntegerField(write_only=True)  # write_only ensures it's not included in the response
    company_user = serializers.SerializerMethodField(read_only=True)


    def get_company_user(self, obj):
        users = obj.company_user.all()  # Assuming company_user is a related field
        if users:
            return users[0].user_id
        return None
    
    def create(self, validated_data):
        part_id = validated_data.pop('part', None)
        supplier_id = validated_data.pop('supplier', None)
        facility_id = validated_data.pop('facility', None)
        user_id = validated_data.pop('user_id', None)  # Pop the user_id
        
        if not part_id:
            raise serializers.ValidationError({"part": "This field is required."})
        
        try:
            part = Part.nodes.get(part_number=part_id)
        except Part.DoesNotExist:
            raise serializers.ValidationError({"part": "Invalid part ID."})
        
        # Calculate total_spend if not provided
        if 'total_spend' not in validated_data or validated_data['total_spend'] == 0.0:
            validated_data['total_spend'] = validated_data['price_per_part'] * validated_data['quantity']
        
        inventory_spend = InventorySpend(**validated_data)
        inventory_spend.save()
        inventory_spend.part.connect(part)
        
        if supplier_id:
            try:
                supplier = Supplier.nodes.get(supplier_id=supplier_id)
                inventory_spend.supplier.connect(supplier)
            except Supplier.DoesNotExist:
                raise serializers.ValidationError({"supplier": "Invalid supplier ID."})
        
        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                inventory_spend.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})
            

        if user_id:
            try:
                user = CustomUser.nodes.get(user_id=user_id)
                inventory_spend.company_user.connect(user)  # Connect the Sales  to the CustomUser
            except InventorySpend.DoesNotExist:
                print("User with id {user_id} does not exist.")  # Debug: Check user existence

        return inventory_spend
    

    def update(self, instance, validated_data):
        # Handle relationships
        part_id = validated_data.pop('part', None)
        supplier_id = validated_data.pop('supplier', None)
        facility_id = validated_data.pop('facility', None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Recalculate total_spend if price or quantity changed
        if 'price_per_part' in validated_data or 'quantity' in validated_data:
            instance.total_spend = instance.price_per_part * instance.quantity

        # Update relationships if provided
        if part_id:
            try:
                part = Part.nodes.get(part_number=part_id)
                instance.part.disconnect_all()
                instance.part.connect(part)
            except Part.DoesNotExist:
                raise serializers.ValidationError({"part": "Invalid part ID."})

        if supplier_id:
            try:
                supplier = Supplier.nodes.get(supplier_id=supplier_id)
                instance.supplier.disconnect_all()
                instance.supplier.connect(supplier)
            except Supplier.DoesNotExist:
                raise serializers.ValidationError({"supplier": "Invalid supplier ID."})

        if facility_id:
            try:
                facility = Facility.nodes.get(facility_id=facility_id)
                instance.facility.disconnect_all()
                instance.facility.connect(facility)
            except Facility.DoesNotExist:
                raise serializers.ValidationError({"facility": "Invalid facility ID."})

        instance.save()
        return instance