from rest_framework import status
from rest_framework.response import Response
from proj_res_mgmt_app.models import Tasks
from proj_res_mgmt_app.serializer import TasksSerializer


class TasksApi:
    def create_tasks_data(self, request):
        try:
            serializer = TasksSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save(created_by=request.user)

            return Response({
                "status": True,
                "message": "Task created successfully.",
                "task_id": serializer.instance.id,
                "data": serializer.data,
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            print(e)
            return Response({
                "status": False,
                "message": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    def edit_tasks_data(self, request):
        try:
            task_id = request.data.get('task_id')

            if not task_id:
                return Response({
                    "status": False,
                    "message": "task_id is required."
                }, status=status.HTTP_400_BAD_REQUEST)

            task = Tasks.objects.filter(id=task_id).first()

            if not task:
                return Response({
                    "status": False,
                    "message": "Task not found."
                }, status=status.HTTP_404_NOT_FOUND)

            serializer = TasksSerializer(task, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()

            return Response({
                "status": True,
                "message": "Task updated successfully.",
                "task_id": task.id,
                "data": serializer.data,
            }, status=status.HTTP_200_OK)
        except Exception as e:
            print(e)
            return Response({
                "status": False,
                "message": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    def delete_tasks_data(self, request):
        try:
            task_id = request.data.get('task_id')

            if not task_id:
                return Response({
                    "status": False,
                    "message": "task_id is required."
                }, status=status.HTTP_400_BAD_REQUEST)

            task = Tasks.objects.filter(id=task_id).first()

            if not task:
                return Response({
                    "status": False,
                    "message": "Task not found."
                }, status=status.HTTP_404_NOT_FOUND)

            task.delete()

            return Response({
                "status": True,
                "message": "Task deleted successfully.",
                "task_id": int(task_id)
            }, status=status.HTTP_200_OK)
        except Exception as e:
            print(e)
            return Response({
                "status": False,
                "message": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

