from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from apps.SPEL.models import Publicacion


class SPELListView(ListView):
    model = Publicacion
    template_name = 'SPEL/list.html'
    context_object_name = 'publicaciones'

class SPELCreateView(CreateView):
    model = Publicacion
    fields = '__all__'
    template_name = 'SPEL/create.html'
    success_url = reverse_lazy('SPEL:SPEL_list')

class SPELUpdateView(UpdateView):
    model = Publicacion
    fields = '__all__'
    template_name = 'SPEL/update.html'
    success_url = reverse_lazy('SPEL:SPEL_list')  

class SPELDeleteView(DeleteView):
    model = Publicacion
    template_name = 'SPEL/delete.html'
    success_url = reverse_lazy('SPEL:SPEL_list')