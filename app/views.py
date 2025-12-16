from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView, FormView

from app.form import CreateContact
from app.models import Portfolio, Comment, Service


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['portfolios'] = Portfolio.objects.all()
        context['comments'] = Comment.objects.all()
        context['services'] = Service.objects.all()
        return context


class ContactView(FormView):
    form_class = CreateContact
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)