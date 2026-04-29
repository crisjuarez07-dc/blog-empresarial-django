from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm


def home(request):
    """Vista de inicio."""
    posts_recientes = Post.objects.all()[:3]
    return render(request, 'blog/home.html', {
        'posts_recientes': posts_recientes,
        'hero_url': 'blog/hero.jpg',
    })


def about(request):
    """Vista acerca de mí."""
    return render(request, 'blog/about.html')


class PostListView(ListView):
    """Lista todos los posts. Permite búsqueda por título."""
    model = Post
    template_name = 'blog/listar_posts.html'
    context_object_name = 'posts'

    def get_queryset(self):
        queryset = Post.objects.all()
        busqueda = self.request.GET.get('busqueda')
        if busqueda:
            queryset = queryset.filter(titulo__icontains=busqueda)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['busqueda'] = self.request.GET.get('busqueda', '')
        return context


class PostDetailView(DetailView):
    """Muestra el detalle de un post."""
    model = Post
    template_name = 'blog/detalle_post.html'
    context_object_name = 'post'


class PostUpdateView(LoginRequiredMixin, UpdateView):
    """Edita un post existente. Requiere login."""
    model = Post
    form_class = PostForm
    template_name = 'blog/formulario_post.html'
    success_url = reverse_lazy('listar_posts')


class PostDeleteView(LoginRequiredMixin, DeleteView):
    """Elimina un post. Requiere login."""
    model = Post
    template_name = 'blog/confirmar_eliminar.html'
    success_url = reverse_lazy('listar_posts')


@login_required
def crear_post(request):
    """Crea un nuevo post. Requiere login."""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            return redirect('listar_posts')
    else:
        form = PostForm()
    return render(request, 'blog/formulario_post.html', {'form': form})