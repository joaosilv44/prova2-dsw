from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required, permission_required
from .forms import ProjetoForm, IntegranteFormSet
from .models import Projeto


class ProjetoListView(ListView):
    model = Projeto
    context_object_name = "Projetos"


class ProjetoDetailView(DetailView):
    model = Projeto

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["projetos_list"] = Book.objects.all()
        
        return context


class ProjetoCreateView(CreateView):
    model = Projeto
    form_class = ProjetoForm
    formset = IntegranteFormSet
    success_url = [projetos:detalhe]


@login_required
@permission_required
class ProjetoUpdateView(UpdateView):
    model = Projeto
    form_class = ProjetoForm
    formset = IntegranteFormSet
    success_url = [projetos:detalhe]


@login_required
@permission_required
class ProjtoDeleteView(DeleteView):
    model = Projeto
    
    success_url = [projetos:index]