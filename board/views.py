from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ItemPost, Category
from .forms import ItemPostForm

def post_list(request):
    posts = ItemPost.objects.filter(is_verified=True, is_resolved=False).order_by('-date_posted')
    categories = Category.objects.all()

    # Searching and Filtering
    query = request.GET.get('q')
    category_id = request.GET.get('category')

    if query:
        posts = posts.filter(title__icontains=query)
    
    if category_id:
        posts = posts.filter(category_id=category_id)

    context = {
        'posts': posts,
        'categories': categories,
        'current_query': query,
        'current_category': category_id,
    }
    return render(request, 'board/post_list.html', context)

def post_create(request):
    if request.method == 'POST':
        form = ItemPostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your post has been submitted and is awaiting administrator verification!')
            return redirect('post_list')
    else:
        form = ItemPostForm()
    
    return render(request, 'board/post_form.html', {'form': form})

def post_resolve(request, pk):
    if request.method == 'POST':
        post = ItemPost.objects.get(pk=pk)
        post.is_resolved = True
        post.save()
        messages.success(request, f"Item '{post.title}' has been marked as resolved and removed from the board.")
    return redirect('post_list')
