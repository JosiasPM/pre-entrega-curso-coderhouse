from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm

# Muestra la página de inicio del blog.
def inicio(request):
    return render(request, 'posts/inicio.html')


# Muestra la página acerca del blog.
def acerca(request):
    return render(request, 'posts/acerca.html')

# Muestra la lista de publicaciones.
def lista_posts(request):
    posts = Post.objects.all().order_by("-fecha_creacion")
    return render(request, 'posts/lista_posts.html', {'posts': posts})

# Muestra el detalle de una publicación.
def detalle_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'posts/detalle_post.html', {'post': post})

# Permite crear una nueva publicación.
def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            return redirect('detalle_post', post_id=post.id)
    else:
        form = PostForm()

    return render(request, 'posts/post_form.html', {'form': form})

# Permite editar una publicación existente.
def editar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('detalle_post', post_id=post.id)
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/post_form.html', {'form': form, 'post': post})

# Permite eliminar una publicación existente.
def eliminar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        if post.imagen:
            imagen = post.imagen

            imagen_en_uso = Post.objects.exclude(
                id=post.id
            ).filter(imagen=imagen.name).exists()

            if not imagen_en_uso:
                imagen.delete(save=False)

        post.delete()
        return redirect('lista_posts')

    return render(request, 'posts/post_confirm_delete.html', {'post': post})