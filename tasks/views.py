from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import TaskForm
from .models import Task


def task_list(request):
    tasks = Task.objects.all()
    context = {
        "tasks": tasks,
        "total": tasks.count(),
        "pending_count": tasks.filter(completed=False).count(),
        "completed_count": tasks.filter(completed=True).count(),
    }
    return render(request, "tasks/task_list.html", context)


@require_http_methods(["GET", "POST"])
def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Task added successfully.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Add New Task"})


@require_http_methods(["GET", "POST"])
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Task updated successfully.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Edit Task", "task": task})


@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    messages.success(request, f"Task marked as {'completed' if task.completed else 'pending'}.")
    return redirect("task_list")


@require_http_methods(["GET", "POST"])
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        messages.success(request, "Task deleted.")
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
