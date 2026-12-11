from django.shortcuts import render,redirect,get_object_or_404
from .models import Task
def dashboard(request):
    return render(request,"board/dashboard.html",{"tasks":Task.objects.order_by("status","due_date")})
def add_task(request):
    if request.method=="POST":
        title=request.POST.get("title","").strip()
        if title: Task.objects.create(title=title,description=request.POST.get("description",""),assignee=request.POST.get("assignee",""))
    return redirect("dashboard")
def change_status(request,task_id):
    task=get_object_or_404(Task,pk=task_id)
    order=["todo","doing","done"]
    task.status=order[(order.index(task.status)+1)%len(order)]
    task.save(update_fields=["status"])
    return redirect("dashboard")
