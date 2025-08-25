from neomodel import (
    StringProperty, IntegerProperty, FloatProperty,
    UniqueIdProperty, RelationshipTo, DateProperty
)
from django_neomodel import DjangoNode
import random
import string
# Added by Anwar
from account.models import*

def generate_7_digit_id():
    # Generate a random 7-digit number
    return ''.join(random.choices(string.digits, k=7))

class Facility(DjangoNode):
    facility_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    facility_name = StringProperty(max_length=255)
    loc_facility_lat = FloatProperty()
    loc_facility_long = FloatProperty()
    facility_country = StringProperty(max_length=255)
    facility_continent = StringProperty(max_length=255)

     
    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Facility

    
    
    class Meta:
        app_label = 'manufacture'
    
    def __str__(self):
        return self.facility_name

class Plant(DjangoNode):
    plant_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    plant_name = StringProperty(max_length=255)
    loc_plant_lat = FloatProperty()
    loc_plant_long = FloatProperty()
    plant_country = StringProperty(max_length=255)
    plant_state = StringProperty(max_length=255)
    plant_city = StringProperty(max_length=255)
    plant_continent = StringProperty(max_length=255)

    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Plant

    
    class Meta:
        app_label = 'manufacture'
    
    def __str__(self):
        return self.plant_name

class ProcessFlow(DjangoNode):
    process_id = UniqueIdProperty()
    ship_source = StringProperty(max_length=255)
    mkt_org = StringProperty(max_length=255)
    line_no = IntegerProperty()
    eff_date = DateProperty()
    non_eff_date = DateProperty(required=False)
    ord_frez_ltm = IntegerProperty()
    min_ltm = IntegerProperty()
    max_ltm = IntegerProperty()
    ltm_unit = StringProperty(max_length=50)
    mng_dist_ind = StringProperty(max_length=50)
    
    partnumber = RelationshipTo('inventory.models.Part', 'FOR_PART')
    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH ProcessFlow
    
    class Meta:
        app_label = 'manufacture'
    
    def __str__(self):
        return f"ProcessFlow - {self.ship_source}"

class Made(DjangoNode):
    made_id = UniqueIdProperty()
    date_order_received = DateProperty()
    date_order_made = DateProperty()
    date_order_shipped = DateProperty()
    partmade_cost = FloatProperty()
    
    partnumber = RelationshipTo('inventory.models.Part', 'IS_PART')
    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Made
    
    class Meta:
        app_label = 'manufacture'
    
    def __str__(self):
        return f"Made - {self.date_order_made}"