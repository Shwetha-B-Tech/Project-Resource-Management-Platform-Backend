from rest_framework import status
from rest_framework.response import Response

from proj_res_mgmt_app.models import Users
from proj_res_mgmt_app.serializer import UserSerializer

class UserApis:
    def upload_profile_picture(self, request):
        try:
            if not request.user or not request.user.is_authenticated:
                return Response(
                    {"error": "Authentication required"},
                    status=status.HTTP_401_UNAUTHORIZED,
                )

            profile_picture = request.FILES.get("profile_picture")
            if not profile_picture:
                return Response(
                    {"error": "profile_picture file is required"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if not str(profile_picture.content_type).startswith("image/"):
                return Response(
                    {"error": "Only image files are allowed"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            user = request.user
            user.profile_picture = profile_picture
            user.save(update_fields=["profile_picture"])

            serializer = UserSerializer(user, context={"request": request})
            return Response(
                {
                    "message": "Profile picture uploaded successfully",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            print(e)
            return Response(
                {"error": "Failed to upload profile picture"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def get_user_details(self, request):
        try:
            users = Users.objects.filter(id=request.user.id)
            serializer = UserSerializer(users, many=True, context={"request": request})
            return Response(
                {
                    "message": "User details fetched successfully",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            print(e)
            return Response(
                {"error": "Failed to fetch user details"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def get_team_members(self, request):
        try:
            if not request.user or not request.user.is_authenticated:
                return Response(
                    {"error": "Authentication required"},
                    status=status.HTTP_401_UNAUTHORIZED,
                )

            current_user = Users.objects.filter(id=request.user.id).first()
            if not current_user:
                return Response(
                    {"error": "User not found"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            if not current_user.user_team_id:
                return Response(
                    {"error": "Current user does not belong to any team"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            team_members = Users.objects.filter(user_team=current_user.user_team).order_by("email")
            serializer = UserSerializer(team_members, many=True, context={"request": request})

            return Response(
                {
                    "message": "Team members fetched successfully",
                    "team": current_user.user_team.name,
                    "count": team_members.count(),
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            print(e)
            return Response(
                {"error": "Failed to fetch team members"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

