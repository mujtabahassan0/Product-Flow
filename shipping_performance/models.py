from neomodel import StructuredNode, StringProperty, IntegerProperty, DateProperty, RelationshipTo, UniqueIdProperty 
import random
import string
from account.models import CustomUser

def generate_7_digit_id():
    # Generate a random 7-digit number
    return ''.join(random.choices(string.digits, k=7))


class Group(StructuredNode):
    group_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    group_name = StringProperty(required=True)

    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Made


    def __str__(self):
        return self.group_name

class Assembly(StructuredNode):
    assembly_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    assembly_name = StringProperty(required=True)
    
    group = RelationshipTo(Group, 'BELONGS_TO')
    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Made


    def __str__(self):
        return self.assembly_name

class ShippingPerformance(StructuredNode):
    order_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    order_date = DateProperty(required=True)
    order_ship = DateProperty(required=True)
    quantity_ship = IntegerProperty(required=True)

    facility = RelationshipTo('manufacture.models.Facility', 'SHIPPED_FROM')
    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Made


    def __str__(self):
        return f"Shipped: {self.quantity_ship} on {self.order_ship}"