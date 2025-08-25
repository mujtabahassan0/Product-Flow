from django.contrib.auth.models import AnonymousUser
import jwt
from django.conf import settings
from rest_framework_simplejwt.exceptions import TokenError
from django.utils.deprecation import MiddlewareMixin
from account.models import CustomUser

class JWTNeo4jAuthMiddleware(MiddlewareMixin):
    def process_request(self, request):
        auth_header = request.META.get("HTTP_AUTHORIZATION", "")
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
            try:
                # Decode the JWT token and verify expiration
                decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"], options={"verify_exp": True})
                user_id = decoded.get("user_id")  # or use email or custom claim

                print("Got the user ID--------", user_id)
                if user_id:
                    # Fetch user from Neo4j using the custom method (no Django DB queries)
                    user = CustomUser.nodes.get_or_none(user_id=int(user_id))
                    print("Got the user--------", user)

                    if user:
                        print("Got the user 1--------", user)

                        class Neo4jUserWrapper:
                            def __init__(self, neo_user):
                                self.neo_user = neo_user
                                self.id = neo_user.user_id  # or .element_id if needed
                                self.is_authenticated = True
                                print("Got the user 2--------", user)


                            def __getattr__(self, attr):
                                print("Got the user 3--------", user)
                                return getattr(self.neo_user, attr)

                        # Assign the user object to request.user without triggering DB queries
                        request.user = Neo4jUserWrapper(user)
                        print("=======Checking request.user", request.user)
                    else:
                        # If user is not found in Neo4j, assign AnonymousUser
                        request.user = AnonymousUser()
                else:
                    # If no user ID in the JWT, assign AnonymousUser
                    request.user = AnonymousUser()
            except jwt.ExpiredSignatureError:
                # Token has expired, assign AnonymousUser
                request.user = AnonymousUser()
            except jwt.DecodeError:
                # Invalid token, assign AnonymousUser
                request.user = AnonymousUser()
            except TokenError:
                # Token error, assign AnonymousUser
                request.user = AnonymousUser()
        else:
            # If no authorization header, assign AnonymousUser
            request.user = AnonymousUser()

