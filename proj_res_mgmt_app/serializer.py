from rest_framework import serializers

from proj_res_mgmt_app.models import (
    Users,
    Projects,
    Tasks,
    Allocations,
    Comments,
    UsersTimesheetLog,Teams
)

class TeamsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teams
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    user_team = serializers.ReadOnlyField(source='user_team.name')
    profile_picture_url = serializers.SerializerMethodField()
    manager_name = serializers.SerializerMethodField()
    def get_profile_picture_url(self, obj):
        if not obj.profile_picture:
            return None
        request = self.context.get('request')
        url = obj.profile_picture.url
        return request.build_absolute_uri(url) if request else url

    def get_manager_name(self, obj):
        if obj.manager:
            return f"{obj.manager.first_name} {obj.manager.last_name}"
        return None

    class Meta:
        model = Users
        fields = '__all__'



class ProjectsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projects
        fields = '__all__'


class TasksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tasks
        fields = '__all__'


class AllocationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Allocations
        fields = '__all__'


class CommentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comments
        fields = '__all__'


class UsersTimesheetLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsersTimesheetLog
        fields = '__all__'