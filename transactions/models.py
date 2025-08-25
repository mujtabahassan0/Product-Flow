from neomodel import StructuredNode, StringProperty, UniqueIdProperty, DateProperty, IntegerProperty, FloatProperty, RelationshipTo
from business_vendors.models import Dealers
from inventory.models import Part
import random
import string
from account.models import CustomUser

def generate_7_digit_id():
    # Generate a random 7-digit number
    return ''.join(random.choices(string.digits, k=7))


class OrderPromDate(StructuredNode):
    order_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    order_date = DateProperty()
    order_prom_date = DateProperty()
    ord_ctl_no = StringProperty(unique=True)

    partnumber = RelationshipTo(Part, "ORDERED_FOR") 
    ship_to_dealer = RelationshipTo(Dealers, "SHIPPED_TO")
    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH OrderPromDate
    def __str__(self):
        return f"Order {self.order_id} - {self.ord_ctl_no}"

class Sales(StructuredNode):
    sales_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    ser_no_pfx = StringProperty()
    ser_no_bdy = StringProperty()
    ord_ctl_no = StringProperty()
    area_dealer_net = FloatProperty()
    sale_date = DateProperty()
    inv_amount = FloatProperty()
    sales_mode = StringProperty()

    partnumber = RelationshipTo(Part, "SOLD_AS")
    dealer = RelationshipTo(Dealers, "SOLD_TO")
    company_user = RelationshipTo('CustomUser', 'HAS_USER') #RELATED A COMPANY WITH Sales
    def __str__(self):
        return f"Sale of {self.sale_date}"
