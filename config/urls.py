from django.contrib import admin
from django.urls import path
from board import views
urlpatterns=[path("admin/",admin.site.urls),path("",views.dashboard,name="dashboard"),path("task/add/",views.add_task,name="add_task"),path("task/<int:task_id>/status/",views.change_status,name="change_status")]
