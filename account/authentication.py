import jwt
import datetime
from django.conf import settings
from rest_framework import authentication
from rest_framework.exceptions import AuthenticationFailed
from .models import CustomUser

class PythonJWTAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        if not auth_header.startswith('Bearer '):
            return None

        token = auth_header.split(' ')[1]

        try:
            # Decode the token
            payload = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=['HS256']
            )

            # Get user_id from token
            user_id = payload.get('user_id')
            if not user_id:
                raise AuthenticationFailed('Invalid token payload')

            # Get user from Neo4j
            try:
                user = CustomUser.nodes.get(user_id=int(user_id))
            except CustomUser.DoesNotExist:
                raise AuthenticationFailed('User not found')

            return (user, None)  # User object is directly from Neo4j

        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed('Token expired')
        except jwt.DecodeError:
            raise AuthenticationFailed('Invalid token')
        except Exception as e:
            raise AuthenticationFailed(f'Authentication failed: {str(e)}')


# Helper functions for token generation
def generate_access_token(user):
    payload = {
        'user_id': user.user_id,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=5),
        'iat': datetime.datetime.utcnow()
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm='HS256'
    )

def generate_refresh_token(user):
    payload = {
        'user_id': user.user_id,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7),
        'iat': datetime.datetime.utcnow()
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm='HS256'
    )

