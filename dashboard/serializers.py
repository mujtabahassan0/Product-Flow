from rest_framework import serializers


# Mini customer serializer to show only the 4 selected fields to user in dashboard
class CustomerMiniSerializer(serializers.Serializer):
    customer_id = serializers.CharField()
    customer_name = serializers.CharField()
    loc_customer_lat = serializers.FloatField()
    loc_customer_long = serializers.FloatField()

# Mini Dealer serializer to show only the 4 selected fields to user in dashboard
class DealerMiniSerializer(serializers.Serializer):
    dealer_id = serializers.CharField()
    dealer_name = serializers.CharField()
    loc_dealer_lat = serializers.FloatField()
    loc_dealer_long = serializers.FloatField()

# Mini Plant serializer to show only the 4 selected fields to user in dashboard
class PlantMiniSerializer(serializers.Serializer):
    plant_id = serializers.CharField()
    plant_name = serializers.CharField()
    loc_plant_lat = serializers.FloatField()
    loc_plant_long = serializers.FloatField()

# Mini Plant serializer to show only the 4 selected fields to user in dashbaord
class FacilityMiniSerializer(serializers.Serializer):
    facility_id = serializers.CharField()
    facility_name = serializers.CharField()
    loc_facility_lat = serializers.FloatField()
    loc_facility_long = serializers.FloatField()


class SupplierMiniSerializer(serializers.Serializer):
    supplier_id = serializers.CharField()
    supplier_name = serializers.CharField()
    loc_supplier_lat = serializers.FloatField()
    loc_supplier_long = serializers.FloatField()

