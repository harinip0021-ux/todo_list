from django.shortcuts import render, redirect, get_object_or_404
from .models import Task,Category
from .forms import TaskForm
from django.core.paginator import Paginator
from django.utils import timezone
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth import login, logout,update_session_auth_hash
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm

# CREATE
def create_task(request):
    form = TaskForm()

    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Task created successfully!")
            return redirect('task_list')

    return render(request, 'tasks/create.html', {'form': form})


# READ
@login_required
def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    categories = Category.objects.all()

    category_id = request.GET.get('category')

    if category_id:
        tasks = tasks.filter(category_id=category_id)

    context = {
        'tasks': tasks,
        'categories': categories,
    }

    status = request.GET.get('status', '')
    priority = request.GET.get('priority', '')
    search = request.GET.get('search', '')

    if status:
        tasks = tasks.filter(status=status)

    if priority:
        tasks = tasks.filter(priority=priority)

    if search:
       tasks = tasks.filter(
        Q(title__icontains=search) |
        Q(description__icontains=search) |
        Q(assignee__icontains=search) |
        Q(status__icontains=search) |
        Q(priority__icontains=search)
    )

    paginator = Paginator(tasks, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'tasks/list.html', {
        'page_obj': page_obj,
        'status': status,
        'priority': priority,
        'search': search,
        'context': context,
        'categories': categories,
    })

# UPDATE
def update_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            task = form.save(commit=False)

            if task.status == 'Completed':
                if task.completed_at is None:
                    task.completed_at = timezone.now()
            else:
                task.completed_at = None

            task.save()

            messages.success(request, "Task updated successfully!")
            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/update.html', {'form': form})



# DELETE
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        task.delete()
        messages.success(request, "Task deleted successfully!")
        return redirect('task_list')

    return render(request, 'tasks/delete.html', {'task': task})

#Dashboard
def dashboard(request):

    total_tasks = Task.objects.count()

    todo_tasks = Task.objects.filter(status='To Do').count()

    in_progress_tasks = Task.objects.filter(
        status='In Progress'
    ).count()

    completed_tasks = Task.objects.filter(
        status='Completed'
    ).count()

    high_priority_tasks = Task.objects.filter(
        priority='High'
    ).count()

    # Task Completion Percentage
    if total_tasks > 0:
        completion_percentage = int(
            (completed_tasks / total_tasks) * 100
        )
    else:
        completion_percentage = 0

    recent_tasks = Task.objects.all().order_by('-created_at')[:5]

    context = {
        'total_tasks': total_tasks,
        'todo_tasks': todo_tasks,
        'in_progress_tasks': in_progress_tasks,
        'completed_tasks': completed_tasks,
        'high_priority_tasks': high_priority_tasks,
        'completion_percentage': completion_percentage,
        'recent_tasks': recent_tasks,
    }

    return render(request, 'dashboard.html', context)

def bulk_delete(request):
    if request.method == "POST":

        action = request.POST.get('action')

        if action == 'delete_selected':
            task_ids = request.POST.getlist('task_ids')

            if task_ids:
                Task.objects.filter(id__in=task_ids).delete()
                messages.success(request, "Selected tasks deleted successfully!")
            else:
                messages.warning(request, "Please select tasks to delete!")

        elif action == 'delete_all':
            Task.objects.all().delete()
            messages.success(request, "All tasks deleted successfully!")

    return redirect('task_list')

def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect('task_list')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })

def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect('task_list')

    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {
        'form': form
    })

def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def profile(request):
    user = request.user

    return render(request, 'registration/profile.html', {
        'user': user
    })
@login_required
def edit_profile(request):

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('profile')

    else:
        form = ProfileForm(instance=request.user)

    return render(request, 'registration/edit-profile.html', {
        'form': form
    })

@login_required
def change_password(request):

    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()

            update_session_auth_hash(request, user)

            messages.success(request, 'Password changed successfully!')

            return redirect('profile')

    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'registration/change_password.html', {
        'form': form
    })