from rest_framework import status
from rest_framework.response import Response
from proj_res_mgmt_app.models import Projects, Users
class ProjectsApi:
    def create_project_data(self, request):
        try:
            project = Projects.objects.create(
                name=request.data.get('name'),
                description=request.data.get('description'),
                manager_id=request.data.get('manager'),
                status=request.data.get('status', 0),
                start_date=request.data.get('start_date'),
                end_date=request.data.get('end_date'),
                budget=request.data.get('budget', 0),
                priority=request.data.get('priority', 0),
                created_by_id=request.user.id  # or request.data.get('created_by')
            )

            return Response({
                "status": True,
                "message": "Project created successfully.",
                "project_id": project.id
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            print(e)
            return Response({
                "status": False,
                "message": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    def get_project_data(self, request):
        try:
            projects = Projects.objects.select_related('manager', 'created_by').all().order_by('-date_created')

            data = []

            for project in projects:
                data.append({
                    "id": project.id,
                    "name": project.name,
                    "description": project.description,
                    "manager": {
                        "id": project.manager.id if project.manager else None,
                        "name": project.manager.first_name if project.manager else None
                    },
                    "status": project.status,
                    "start_date": project.start_date,
                    "end_date": project.end_date,
                    "budget": float(project.budget),
                    "priority": project.priority,
                    "created_by": {
                        "id": project.created_by.id if project.created_by else None,
                        "name": project.created_by.first_name if project.created_by else None
                    },
                    "date_created": project.date_created
                })

            return Response({
                "status": True,
                "count": len(data),
                "data": data
            }, status=status.HTTP_200_OK)

        except Exception as e:
            print(e)
            return Response({
                "status": False,
                "message": str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    def edit_project_data(self, request):
        try:
            project_id = request.data.get('project_id')
            if project_id:
                rate_card = Projects.objects.get(id=request.data['project_id'])
                serializer = self.get_serializer(rate_card, data=request.data, partial=True)
                serializer.is_valid(raise_exception=True)
                self.perform_update(serializer)
            return Response({"message": "Project updated successfully."}, status=status.HTTP_200_OK)
        except Exception as e:
            print(e)
            return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete_project_data(self, request):
        try:
            project_id = request.data.get('project_id')
            Projects.objects.filter(id=project_id).delete()
            return Response({"message": "Project deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            print(e)
            return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)