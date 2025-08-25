from neomodel import (
    StringProperty, UniqueIdProperty, IntegerProperty, DateProperty,
    FloatProperty, RelationshipTo, RelationshipFrom, StructuredRel
)
from django_neomodel import DjangoNode
import random
import string
# Added by Anwar
from account.models import*

def generate_7_digit_id():
    # Generate a random 7-digit number
    return ''.join(random.choices(string.digits, k=7))

class Part(DjangoNode):
    part_number = StringProperty(unique_index=True, default=generate_7_digit_id)  
    part_name = StringProperty(max_length=255)
    model = StringProperty(max_length=255)
    part_type = StringProperty(max_length=255)
    code_product = StringProperty(max_length=255)
    code_process = StringProperty(max_length=255)
    pf_made_sold = StringProperty(max_length=255) 

    company_user = RelationshipTo('account.models.CustomUser', 'HAS_USER') #RELATED A COMPANY WITH PART

    class Meta:
        app_label = 'inventory'
    
    def __str__(self):
        return self.part_name
    
class PartTransaction(DjangoNode):
    transaction_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    quantity_purchased = IntegerProperty(default=0)
    quantity_made = IntegerProperty(default=0)
    quantity_sold = IntegerProperty(default=0)
    
    part = RelationshipTo('inventory.models.Part', 'FOR_PART')
    supplier = RelationshipTo('business_vendors.models.Supplier', 'FROM_SUPPLIER')
    plant = RelationshipTo('manufacture.models.Plant', 'AT_PLANT')
    assembly = RelationshipTo('shipping_performance.models.Assembly', 'FOR_ASSEMBLY')
    customer = RelationshipTo('business_vendors.models.Customer', 'TO_CUSTOMER')
    facility = RelationshipTo('manufacture.models.Facility', 'AT_FACILITY')
    company_user = RelationshipTo('account.models.CustomUser', 'HAS_USER') #RELATED A COMPANY WITH PartTransaction

    class Meta:
        app_label = 'inventory'
    
    def __str__(self):
        return f"Transaction {self.transaction_id}"

class MaterialFlow(DjangoNode):
    material_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    model_sold = StringProperty(max_length=100)
    part_numbers_made = StringProperty(max_length=100)
    part_number_group = StringProperty(max_length=100)
    part_numbers_sold = StringProperty(max_length=100)
    
    partnumber = RelationshipTo('inventory.models.Part', 'USES_PART')
    supplier = RelationshipTo('business_vendors.models.Supplier', 'FROM_SUPPLIER')
    customer = RelationshipTo('business_vendors.models.Customer', 'TO_CUSTOMER')
    facility = RelationshipTo('manufacture.models.Facility', 'AT_FACILITY')
    company_user = RelationshipTo('account.models.CustomUser', 'HAS_USER') #RELATED A COMPANY WITH MATERIAL

    class Meta:
        app_label = 'inventory'
    
    def __str__(self):
        return f"Material Flow {self.material_id}"

class InventorySpend(DjangoNode):
    inventory_id = StringProperty(unique_index=True, default=generate_7_digit_id)
    inv_issue_date = DateProperty()
    po_number = StringProperty(max_length=100, unique_index=True)
    price_per_part = FloatProperty()  
    quantity = IntegerProperty()
    total_spend = FloatProperty(default=0.0) 
    
    part = RelationshipTo('inventory.models.Part', 'SPENDS_ON_PART')
    supplier = RelationshipTo('business_vendors.models.Supplier', 'FROM_SUPPLIER')
    facility = RelationshipTo('manufacture.models.Facility', 'AT_FACILITY')
    company_user = RelationshipTo('account.models.CustomUser', 'HAS_USER') #RELATED A COMPANY WITH InventorySpend

    class Meta:
        app_label = 'inventory'
    
    def __str__(self):
        return f"PO: {self.po_number}"