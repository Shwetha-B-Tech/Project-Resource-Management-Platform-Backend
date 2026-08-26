from rest_framework.response import Response
from rest_framework import status
from proj_res_mgmt_app.models import Users
from proj_res_mgmt_app.serializer import UserSerializer
from rest_framework.authtoken.models import Token

class UserLoginApis:
    def create_user_details(self, request):
        try:
            email = request.data.get('email')
            username = request.data.get('username')  # ✅ ADD THIS

            if Users.objects.filter(email=email).exists():
                print("yess")
                return Response(
                    {"message": "User already exists. Please login."},
                    status=status.HTTP_406_NOT_ACCEPTABLE
                )

            user = Users.objects.create_user(
                username=username,  # ✅ REQUIRED FIX
                email=email,
                password=request.data.get('password'),
                first_name=request.data.get('first_name', ''),
                last_name=request.data.get('last_name', '')
            )

            token, _ = Token.objects.get_or_create(user=user)

            return Response({
                "message": "User registered successfully",
                "token": token.key
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            print(e)
            return Response(
                {"error": "Registration failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def login_user(self, request):
        try:
            email = request.data.get('email')
            password = request.data.get('password')

            user = Users.objects.filter(email=email).first()

            if user and user.check_password(password):
                token, _ = Token.objects.get_or_create(user=user)

                return Response({
                    "message": "Login successful",
                    "token": token.key
                }, status=status.HTTP_200_OK)

            return Response(
                {"message": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        except Exception as e:
            print(e)
            return Response(
                {"error": "Login failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )