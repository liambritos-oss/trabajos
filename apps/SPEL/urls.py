from django.urls import path
from .views import SPELListView, SPELCreateView, SPELUpdateView, SPELDeleteView

app_name = "SPEL"

urlpatterns = [
    path('', SPELListView.as_view(), name='SPEL_list'),
    path('nuevo/', SPELCreateView.as_view(), name='SPEL_create'),
    path('<int:pk>/editar/', SPELUpdateView.as_view(), name='SPEL_update'),
    path('<int:pk>/eliminar/', SPELDeleteView.as_view(), name='SPEL_delete'),
]