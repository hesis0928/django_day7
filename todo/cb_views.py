from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.paginator import Paginator
from django.db.models import Q, Prefetch
from django.views.generic.detail import SingleObjectMixin
from django.http import HttpRequest

from .models import Todo, Comment
from .forms import TodoForm, TodoUpdateForm, CommentForm

class OwnerOrAdminMixin(SingleObjectMixin, UserPassesTestMixin):
    # IDE에 'self.request' 가 HttpRequest 타입임을 알려줍니다.
    request: HttpRequest

    def test_func(self):
        todo = self.get_object()
        return self.request.user.is_staff or todo.user == self.request.user

class TodoListView(LoginRequiredMixin, ListView):
    model = Todo
    template_name = 'todo/todo_list.html'
    context_object_name = 'todos'
    paginate_by = 10

    def get_queryset(self):
        qs = Todo.objects.all() if self.request.user.is_staff else Todo.objects.filter(user=self.request.user)
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(description__icontains=q))
        return qs.order_by('-created_at')

class TodoDetailView(LoginRequiredMixin, OwnerOrAdminMixin, DetailView):
    model = Todo
    template_name = 'todo/todo_info.html'

    def get_queryset(self):
        return super().get_queryset().prefetch_related(
            Prefetch('comments', queryset=Comment.objects.select_related('user'))
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        comments = self.object.comments.all()
        paginator = Paginator(comments, 5)
        page_number = self.request.GET.get('comment_page')
        context['comment_page_obj'] = paginator.get_page(page_number)
        return context

class TodoCreateView(LoginRequiredMixin, CreateView):
    model = Todo
    form_class = TodoForm
    template_name = 'todo/todo_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('todo:cbv_todo_info', kwargs={'pk': self.object.pk})

class TodoUpdateView(LoginRequiredMixin, OwnerOrAdminMixin, UpdateView):
    model = Todo
    form_class = TodoUpdateForm
    template_name = 'todo/todo_form.html'

    def get_success_url(self):
        return reverse('todo:cbv_todo_info', kwargs={'pk': self.object.pk})

class TodoDeleteView(LoginRequiredMixin, OwnerOrAdminMixin, DeleteView):
    model = Todo
    template_name = 'todo/todo_confirm_delete.html'
    success_url = reverse_lazy('todo:cbv_todo_list')

class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm

    def form_valid(self, form):
        todo = get_object_or_404(Todo, pk=self.kwargs['todo_id'])
        form.instance.todo = todo
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        url = reverse('todo:cbv_todo_info', kwargs={'pk': self.kwargs['todo_id']})
        return f"{url}?comment_page=1#comments"

class CommentUpdateView(LoginRequiredMixin, OwnerOrAdminMixin, UpdateView):
    model = Comment
    form_class = CommentForm
    template_name = 'todo/comment_form.html'

    def get_success_url(self):
        url = reverse('todo:cbv_todo_info', kwargs={'pk': self.object.todo.pk})
        return f"{url}?comment_page=1#comments"

class CommentDeleteView(LoginRequiredMixin, OwnerOrAdminMixin, DeleteView):
    model = Comment
    template_name = 'todo/comment_confirm_delete.html'

    def get_success_url(self):
        url = reverse_lazy('todo:cbv_todo_info', kwargs={'pk': self.object.todo.pk})
        return f"{url}?comment_page=1#comments"