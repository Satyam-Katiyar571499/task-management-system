from django.shortcuts import redirect, render
from .models import Task
# Create your views here.
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'task_list.html', {'tasks': tasks})

def add_task(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        Task.objects.create(title=title, description=description)
        return redirect('home')     
    return render(request, 'add_task.html')     
def edit_task(request, pk):
    task = Task.objects.get(pk=pk)
    return render(request, 'edit_task.html', {'task': task})
def delete_task(request, pk):
    task = Task.objects.get(pk=pk)
    task.delete()
    return redirect('home')
def toggle_task(request, pk):
    task = Task.objects.get(pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('home')