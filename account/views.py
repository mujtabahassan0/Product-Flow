from rest_framework.decorators import action
from rest_framework import viewsets, status
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password, check_password
from .models import CustomUser
from .serializers import CustomUserSerializer
from rest_framework.decorators import action
from .authentication import generate_access_token, generate_refresh_token
from rest_framework.views import APIView
from rest_framework.exceptions import AuthenticationFailed
import jwt
from django.conf import settings



class CustomUserViewSet(viewsets.ViewSet):

    @action(detail=False, methods=['post'], url_path='register')
    def register(self, request):
        serializer = CustomUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], url_path='login')
    def login(self, request):
        email = request.data.get("company_email")
        password = request.data.get("password")

        if not email or not password:
            return Response({'error': 'Email and password are required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # Retrieve user based on email
            user = CustomUser.nodes.get(company_email=email)
        except CustomUser.DoesNotExist:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        # Verify password
        if check_password(password, user.password):
            # Generate tokens using our custom functions
            access_token = generate_access_token(user)
            refresh_token = generate_refresh_token(user)

            return Response({
                'access': access_token,
                'refresh': refresh_token,
                'message': 'Login successful'
            })

        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

    @action(detail=False, methods=['post'], url_path='reset-password')
    def reset_password(self, request):
        company_email = request.data.get('company_email')
        new_password = request.data.get('new_password')
        confirm_password = request.data.get('confirm_password')


        if not company_email or not new_password or not confirm_password:
            return Response({'error': 'All fields are required.'}, status=400)

        if new_password != confirm_password:
            return Response({'error': 'Passwords do not match.'}, status=400)

        try:
            user = CustomUser.nodes.get(company_email=company_email)
        except CustomUser.DoesNotExist:
            return Response({'error': 'User not found.'}, status=404)

        user.password = make_password(new_password)
        user.save()

        return Response({'message': 'Password reset successful.'}, status=200)


class CustomAccessTokenFromRefreshView(APIView):

    def post(self, request):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response({"error": "Refresh token is required"}, status=400)

        try:
            # Decode the refresh token
            payload = jwt.decode(
                refresh_token,
                settings.SECRET_KEY,
                algorithms=["HS256"]
            )

            user_id = payload.get("user_id")
            if not user_id:
                raise AuthenticationFailed("Invalid token")

            # Check if user exists
            user = CustomUser.nodes.get(user_id=int(user_id))

            # Generate new access token
            new_access_token = generate_access_token(user)

            return Response({"access": new_access_token})

        except jwt.ExpiredSignatureError:
            return Response({"error": "Refresh token expired"}, status=401)
        except jwt.DecodeError:
            return Response({"error": "Invalid refresh token"}, status=401)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
        




