from rest_framework import viewsets, permissions
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.decorators import action

from proj_res_mgmt_app.CustomApi.ProjectApis import ProjectsApi
from proj_res_mgmt_app.CustomApi.TasksApis import TasksApi
from proj_res_mgmt_app.CustomApi.WorkAllocation import WorkAllocationApi
from proj_res_mgmt_app.models import (
    Users,
    Projects,
    Tasks,
    Allocations,
    Comments,
    UsersTimesheetLog,
)

from proj_res_mgmt_app.serializer import UserSerializer, ProjectsSerializer, TasksSerializer, AllocationsSerializer , CommentsSerializer, UsersTimesheetLogSerializer

from proj_res_mgmt_app.CustomApi.LoginApis import UserLoginApis
from proj_res_mgmt_app.CustomApi.CustomApis import UserApis
class UsersViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    queryset = Users.objects.all()
    lookup_field = 'id'

    permission_classes = (
        permissions.AllowAny,
    )

    @action(methods=['post'], detail=False)
    def create_user_details(self, request):
        return (UserLoginApis.create_user_details(self, request))

    @action(methods=['post'], detail=False)
    def login_user(self, request):
        return (UserLoginApis.login_user(self, request))

    @action(methods=['get'], detail=False, permission_classes=[permissions.IsAuthenticated])
    def get_team_members(self, request):
        return UserApis.get_team_members(self, request)

class ProjectsViewset(viewsets.ModelViewSet):
    serializer_class = ProjectsSerializer
    queryset = Projects.objects.all()
    lookup_field = 'id'
    permission_classes = (
        permissions.IsAuthenticated,
    )
    authentication_classes = (
        TokenAuthentication,
        SessionAuthentication,
    )

    @action(methods=['get'], detail=False)
    def get_user_details(self, request):
        return UserApis.get_user_details(self, request)

    @action(methods=['post'], detail=False)
    def create_project_data(self, request):
        return ProjectsApi.create_project_data(self, request)

    @action(methods=['get'], detail=False)
    def get_project_data(self, request):
        return ProjectsApi.get_project_data(self, request)

    @action(methods=['patch'], detail=False)
    def edit_project_data(self, request):
        return ProjectsApi.edit_project_data(self, request)

    @action(methods=['delete'], detail=False)
    def delete_project_data(self, request):
        return ProjectsApi.delete_project_data(self, request)



class TasksViewset(viewsets.ModelViewSet):
    serializer_class = TasksSerializer
    queryset = Tasks.objects.all()
    lookup_field = 'id'
    permission_classes = (
        permissions.IsAuthenticated,
    )
    authentication_classes = (
        TokenAuthentication,
        SessionAuthentication,
    )

    @action(methods=['post'], detail=False)
    def create_tasks_data(self, request):
        return TasksApi().create_tasks_data(request)

    @action(methods=['patch'], detail=False)
    def edit_tasks_data(self, request):
        return TasksApi().edit_tasks_data(request)

    @action(methods=['delete'], detail=False)
    def delete_tasks_data(self, request):
        return TasksApi().delete_tasks_data(request)


class AllocationsViewset(viewsets.ModelViewSet):
    serializer_class = AllocationsSerializer
    queryset = Allocations.objects.all()
    lookup_field = 'id'
    permission_classes = (
        permissions.IsAuthenticated,
    )
    authentication_classes = (
        TokenAuthentication,
        SessionAuthentication,
    )

    @action(methods=['get'], detail=False)
    def current_user_allocations(self, request):
        return WorkAllocationApi().current_user_allocations(request)


class CommentsViewset(viewsets.ModelViewSet):
    serializer_class = CommentsSerializer
    queryset = Comments.objects.all()
    lookup_field = 'id'
    permission_classes = (
        permissions.IsAuthenticated,
    )
    authentication_classes = (
        TokenAuthentication,
        SessionAuthentication,
    )


class UsersTimesheetLogViewset(viewsets.ModelViewSet):
    serializer_class = UsersTimesheetLogSerializer
    queryset = UsersTimesheetLog.objects.all()
    lookup_field = 'id'
    permission_classes = (
        permissions.IsAuthenticated,
    )
    authentication_classes = (
        TokenAuthentication,
        SessionAuthentication,
    )
