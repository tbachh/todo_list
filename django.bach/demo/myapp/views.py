from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Todo
from datetime import datetime


# =========================
# AUTH - REGISTER
# =========================

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Đăng ký thành công!')
            return redirect('myapp:todo_list')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})

# =========================
# TODO LIST (CẦN LOGIN)
# =========================
@login_required
def todo_list(request):
    todos = Todo.objects.filter(user=request.user)

    context = {
        'todos': todos,
        'total': todos.count(),
        'completed': todos.filter(completed=True).count(),
        'pending': todos.filter(completed=False).count(),
    }
    return render(request, 'myapp/todo_list.html', context)

@login_required
def add_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date_raw = request.POST.get('due_date')

        if not title:
            messages.error(request, 'Vui lòng nhập tiêu đề!')
            return redirect('myapp:todo_list')

        due_date = None
        if due_date_raw:
            try:
                due_date = datetime.strptime(due_date_raw, "%Y-%m-%d").date()
            except ValueError:
                messages.error(request, "Ngày tháng không hợp lệ! Vui lòng chọn đúng định dạng.")
                return redirect('myapp:todo_list')

        Todo.objects.create(
            user=request.user,   # ← THÊM DÒNG NÀY
            title=title,
            description=description,
            due_date=due_date
        )

        messages.success(request, 'Đã thêm công việc mới!')

    return redirect('myapp:todo_list')

@login_required
def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    todo.completed = not todo.completed
    todo.save()

    if todo.completed:
        messages.success(request, f'Đã hoàn thành: {todo.title}')
    else:
        messages.info(request, f'Đã đánh dấu chưa hoàn thành: {todo.title}')

    return redirect('myapp:todo_list')

@login_required
def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    title = todo.title
    todo.delete()
    messages.success(request, f'Đã xóa: {title}')
    return redirect('myapp:todo_list')