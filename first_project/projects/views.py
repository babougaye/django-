from django.shortcuts import render

# Create your views here.
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from .models import Project, Notebook, Collaboration, Rating
from .forms import NotebookForm, CollaborationForm, RatingForm

class ProjectListView(ListView):
    model = Project
    paginate_by = 10
    context_object_name = 'projects'
    template_name = 'projects/project_list.html'

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'projects/project_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['notebooks'] = self.object.notebooks.all()
        context['ratings'] = self.object.ratings.all()
        context['is_collaborator'] = self.object.collaborators.filter(user=self.request.user, is_accepted=True).exists()
        context['rating_form'] = RatingForm()
        return context

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    fields = ['title', 'description', 'analysis_type']
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('project_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class NotebookCreateView(LoginRequiredMixin, CreateView):
    model = Notebook
    form_class = NotebookForm
    template_name = 'projects/notebook_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.project = get_object_or_404(Project, id=self.kwargs['project_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('project_detail', kwargs={'pk': self.kwargs['project_id']})

class CollaborationRequestView(LoginRequiredMixin, CreateView):
    model = Collaboration
    form_class = CollaborationForm
    template_name = 'projects/collaboration_form.html'

    def form_valid(self, form):
        project = get_object_or_404(Project, id=self.kwargs['project_id'])
        form.instance.user = self.request.user
        form.instance.project = project
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('project_detail', kwargs={'pk': self.kwargs['project_id']})

class RatingCreateView(LoginRequiredMixin, CreateView):
    model = Rating
    form_class = RatingForm
    template_name = 'projects/rating_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.project = get_object_or_404(Project, id=self.kwargs['project_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('project_detail', kwargs={'pk': self.kwargs['project_id']})