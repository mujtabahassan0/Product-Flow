from neomodel import (
    StringProperty, IntegerProperty, FloatProperty,
    UniqueIdProperty, RelationshipTo
)
from django_neomodel import DjangoNode
import random
import string

def generate_7_digit_id():
    # Generate a random 7-digit number
    return ''.join(random.choices(string.digits, k=7))


class Customer(DjangoNode):
    customer_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    customer_name = StringProperty(max_length=255)
    loc_customer_lat = FloatProperty()
    loc_customer_long = FloatProperty()
    customer_country = StringProperty(max_length=255)
    customer_state = StringProperty(max_length=255)
    customer_city = StringProperty(max_length=255)
    customer_continent = StringProperty(max_length=255)

    company_user = RelationshipTo('account.models.CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Customer

    class Meta:
        app_label = 'business_vendors'
    
    def __str__(self):
        return self.customer_name


class Dealers(DjangoNode):
    dealer_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    dealer_name = StringProperty(max_length=255)
    loc_dealer_lat = FloatProperty()
    loc_dealer_long = FloatProperty()
    dealer_country = StringProperty(max_length=255)
    dealer_state = StringProperty(max_length=255)
    dealer_city = StringProperty(max_length=255)
    dealer_continent = StringProperty(max_length=255)


    company_user = RelationshipTo('account.models.CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Dealers

    class Meta:
        app_label = 'business_vendors'
    
    def __str__(self):
        return self.dealer_name

class Supplier(DjangoNode):
    supplier_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    supplier_name = StringProperty(max_length=255)
    supplier_country = StringProperty(max_length=255)
    supplier_state = StringProperty(max_length=255)
    supplier_city = StringProperty(max_length=255)
    supplier_continent = StringProperty(max_length=255)
    loc_supplier_lat = FloatProperty()
    loc_supplier_long = FloatProperty()
    total_onhand = IntegerProperty()
    vmi_onhand = IntegerProperty()
    intransit_qty = IntegerProperty()
    transit_time_wk = IntegerProperty()
    wip_onhand = IntegerProperty()

    company_user = RelationshipTo('account.models.CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Supplier


    class Meta:
        app_label = 'business_vendors'
    
    def __str__(self):
        return self.supplier_name