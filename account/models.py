from neomodel import (
    StructuredNode,
    StringProperty,
    IntegerProperty,
    UniqueIdProperty,
    DateTimeProperty
)

class CustomUser(StructuredNode):
    # Unique user_id field with auto-increment
    user_id = IntegerProperty(unique_index=True, required=True)
    company_email = StringProperty(unique_index=True, required=True)
    password = StringProperty(required=True)
    name = StringProperty(required=True)
    country = StringProperty(required=True)
    state = StringProperty(required=False, blank=True)
    description = StringProperty(required=False, blank=True)
    company_website = StringProperty(required = False, blank=True)
    created_at = DateTimeProperty(default_now=True)

    # New Category field
    CATEGORY_CHOICES = {
        'supplier': 'supplier',
        'dealer': 'dealer',
        'customer': 'customer',
        'procurement': 'procurement',
        'supplier-chain' : 'supplier-chain',
        'engineering' : 'engineering',
        'marketing' : 'marketing'
        }
    category = StringProperty(choices=CATEGORY_CHOICES, required=True)


    def __str__(self):
        return f"{self.company_email} (ID: {self.user_id})"

    def get_next_user_id():
        """Static method to get the next available user_id"""
        existing_users = CustomUser.nodes.all()
        if not existing_users:
            return 1
        existing_ids = [user.user_id for user in existing_users if user.user_id is not None]
        return max(existing_ids) + 1 if existing_ids else 1

    def save(self, *args, **kwargs):
        """Auto-assign user_id if not set"""
        if not self.user_id:
            self.user_id = CustomUser.get_next_user_id()
        return super().save(*args, **kwargs)

