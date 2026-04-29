from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('pages/', views.PostListView.as_view(), name='listar_posts'),
    path('pages/<int:pk>/', views.PostDetailView.as_view(), name='detalle_post'),
    path('pages/nuevo/', views.crear_post, name='crear_post'),
    path('pages/<int:pk>/editar/', views.PostUpdateView.as_view(), name='editar_post'),
    path('pages/<int:pk>/eliminar/', views.PostDeleteView.as_view(), name='eliminar_post'),
]