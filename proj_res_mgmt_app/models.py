from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from .managers import UsersManager

class Teams(models.Model):
    name = models.CharField(max_length=255)
    date_created = models.DateTimeField(auto_now_add=True, null=False, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['date_created']

class Users(AbstractUser):
    email = models.EmailField(_('email address'), unique=True)
    first_name = models.CharField(blank=False, max_length=100, null=True)
    last_name = models.CharField(blank=False, max_length=100, null=True)
    objects = UsersManager()
    is_admin = models.BooleanField(default=False)
    twof_auth = models.BooleanField(default=False)
    is_lead = models.BooleanField(default=False)
    is_estimator = models.BooleanField(default=False)
    is_hr = models.BooleanField(default=False)
    user_role = models.CharField(max_length=100, blank=True, null=True)
    office_loc = models.IntegerField(null=True, default=0)
    user_type = models.IntegerField(default=0)
    sick_leaves = models.IntegerField(default=0)
    annual_leaves = models.IntegerField(default=0)
    department = models.CharField(max_length=100, blank=True, null=True)
    weekly_contracted_hours = models.FloatField(default=0, validators=[MinValueValidator(0)])
    user_team = models.ForeignKey(Teams, on_delete=models.SET_NULL, null=True, related_name='user_team')
    employee_id = models.CharField(default=0)
    join_date = models.DateField(null=True, blank=True)
    employee_type = models.CharField(max_length=100, blank=True, null=True)
    profile_picture = models.ImageField(blank=True, null=True, upload_to='profile_pics')
    designation = models.CharField(max_length=100, blank=True, null=True)
    manager = models.ForeignKey("self", on_delete=models.DO_NOTHING, null=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True, null=False, blank=True)

    def __str__(self):
        return self.email

    class Meta:
        ordering = ['email']

class Projects(models.Model):
    # class ProjectStatus(models.TextChoices):
    #     PLANNED = 'planned', 'Planned'
    #     IN_PROGRESS = 'in_progress', 'In Progress'
    #     ON_HOLD = 'on_hold', 'On Hold'
    #     COMPLETED = 'completed', 'Completed'
    #     CANCELLED = 'cancelled', 'Cancelled'
    #
    # class ProjectPriority(models.TextChoices):
    #     LOW = 'low', 'Low'
    #     MEDIUM = 'medium', 'Medium'
    #     HIGH = 'high', 'High'
    #     CRITICAL = 'critical', 'Critical'

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    manager = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='managed_projects')
    status = models.IntegerField(default=0)
    start_date = models.DateField()
    end_date = models.DateField()
    budget = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    priority = models.IntegerField(default=0)
    date_created = models.DateTimeField(auto_now_add=True, null=False, blank=True)
    created_by = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='created_projects')

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['date_created']


class Tasks(models.Model):
    # class TaskStatus(models.TextChoices):
    #     TODO = 'todo', 'To Do'
    #     IN_PROGRESS = 'in_progress', 'In Progress'
    #     BLOCKED = 'blocked', 'Blocked'
    #     DONE = 'done', 'Done'
    #
    # class TaskPriority(models.TextChoices):
    #     LOW = 'low', 'Low'
    #     MEDIUM = 'medium', 'Medium'
    #     HIGH = 'high', 'High'
    #     CRITICAL = 'critical', 'Critical'

    project = models.ForeignKey(Projects, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=255)
    status = models.IntegerField(default=0)
    priority = models.IntegerField(default=0)
    start_date = models.DateField()
    end_date = models.DateField()
    estimated_hours = models.FloatField(default=0, validators=[MinValueValidator(0)])
    logged_hours = models.FloatField(default=0, validators=[MinValueValidator(0)])
    story_points = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    date_created = models.DateTimeField(auto_now_add=True, null=False, blank=True)
    created_by = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='created_tasks')

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['date_created']

class Allocations(models.Model):
    user = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='allocations')
    project = models.ForeignKey(Projects, on_delete=models.CASCADE, related_name='allocations')
    task = models.ForeignKey(Tasks, on_delete=models.SET_NULL, null=True, blank=True, related_name='allocations')
    allocated_hrs = models.FloatField(default=0, validators=[MinValueValidator(0)])
    start_date = models.DateField()
    end_date = models.DateField()
    date_created = models.DateTimeField(auto_now_add=True, null=False, blank=True)
    created_by = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='created_allocations')

    def __str__(self):
        return self.user

    class Meta:
        ordering = ['date_created']


class Comments(models.Model):
    task = models.ForeignKey(Tasks, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(Users, on_delete=models.CASCADE, related_name='task_comments')
    description = models.CharField(max_length=255)
    date_created = models.DateTimeField(auto_now_add=True, null=False, blank=True)
    created_by = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='created_comments')

    def __str__(self):
        return self.task

    class Meta:
        ordering = ['date_created']


class UsersTimesheetLog(models.Model):
    user = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='activity_logs')
    project = models.ForeignKey(Projects, on_delete=models.CASCADE, related_name='activity_logs')
    task = models.ForeignKey(Tasks, on_delete=models.SET_NULL, null=True, blank=True, related_name='activity_logs')
    status = models.IntegerField(default=0)
    start_date = models.DateField()
    end_date = models.DateField()
    date_created = models.DateTimeField(auto_now_add=True, null=False, blank=True)
    created_by = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='created_activitylogs')

    def __str__(self):
        return self.user

    class Meta:
        ordering = ['date_created']
