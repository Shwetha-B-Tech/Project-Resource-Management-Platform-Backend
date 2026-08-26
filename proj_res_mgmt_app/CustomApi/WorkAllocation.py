from rest_framework import status
from rest_framework.response import Response

from proj_res_mgmt_app.models import Allocations


class WorkAllocationApi:
	def current_user_allocations(self, request):
		try:
			allocations = Allocations.objects.select_related(
				'user',
				'project',
				'project__manager',
				'task',
			).filter(user=request.user).order_by('-date_created')

			data = []

			for allocation in allocations:
				project = allocation.project
				task = allocation.task

				data.append({
					'allocation_id': allocation.id,
					'allocated_hrs': allocation.allocated_hrs,
					'start_date': allocation.start_date,
					'end_date': allocation.end_date,
					'date_created': allocation.date_created,
					'project': {
						'id': project.id,
						'name': project.name,
						'description': project.description,
						'status': project.status,
						'priority': project.priority,
						'start_date': project.start_date,
						'end_date': project.end_date,
						'budget': float(project.budget),
						'manager': {
							'id': project.manager.id if project.manager else None,
							'first_name': project.manager.first_name if project.manager else None,
							'last_name': project.manager.last_name if project.manager else None,
							'email': project.manager.email if project.manager else None,
						},
					},
					'task': {
						'id': task.id,
						'title': task.title,
						'status': task.status,
						'priority': task.priority,
						'start_date': task.start_date,
						'end_date': task.end_date,
						'estimated_hours': task.estimated_hours,
						'logged_hours': task.logged_hours,
						'story_points': task.story_points,
					} if task else None,
				})

			return Response({
				'status': True,
				'message': 'Current user allocations fetched successfully.',
				'user': {
					'id': request.user.id,
					'username': request.user.username,
					'first_name': request.user.first_name,
					'last_name': request.user.last_name,
					'email': request.user.email,
					'user_role': request.user.user_role,
					'department': request.user.department,
				},
				'count': len(data),
				'allocations': data,
			}, status=status.HTTP_200_OK)
		except Exception as e:
			print(e)
			return Response({
				'status': False,
				'message': str(e),
			}, status=status.HTTP_400_BAD_REQUEST)

