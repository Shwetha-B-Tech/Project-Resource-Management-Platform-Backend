from django.urls import path, include
from .views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('users', UsersViewSet)
router.register('projects', ProjectsViewset)
router.register('tasks', TasksViewset)
router.register('allocations', AllocationsViewset)
router.register('comments', CommentsViewset)
router.register('users-timesheet-log', UsersTimesheetLogViewset)

urlpatterns = router.urls

urlpatterns = [
    path('', include(router.urls)),
]