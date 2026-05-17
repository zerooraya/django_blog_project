from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Count
from .models import Post, Comment, Tag
from .forms import CommentForm

# ─────────────────────────────────────────
#  HOME — all posts, newest first, paginated
#  Corey's tutorial: PostListView with paginate_by=5 ✓
# ─────────────────────────────────────────
class PostListView(ListView):
    model = Post
    template_name = 'blog/home.html'
    context_object_name = 'posts'
    ordering = ['-date_posted']
    paginate_by = 5

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tags'] = Tag.objects.annotate(post_count=Count('post')).order_by('-post_count')
        return context

# ─────────────────────────────────────────
#  USER POSTS — click a username → see their posts
#  Corey's tutorial: UserPostListView ✓ (added in lesson 11)
# ─────────────────────────────────────────
class UserPostListView(ListView):
    model = Post
    template_name = 'blog/user_posts.html'
    context_object_name = 'posts'
    paginate_by = 5

    def get_queryset(self):
        # 404 if the user doesn't exist — much cleaner than a crash
        user = get_object_or_404(User, username=self.kwargs.get('username'))
        return Post.objects.filter(author=user).order_by('-date_posted')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['post_user'] = get_object_or_404(User, username=self.kwargs.get('username'))
        return context

# ─────────────────────────────────────────
#  TAG POSTS — extra feature: browse by topic
# ─────────────────────────────────────────
class TagPostListView(ListView):
    model = Post
    template_name = 'blog/tag_posts.html'
    context_object_name = 'posts'
    paginate_by = 5

    def get_queryset(self):
        self.tag = get_object_or_404(Tag, slug=self.kwargs.get('slug'))
        return Post.objects.filter(tags=self.tag).order_by('-date_posted')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag'] = self.tag
        context['tags'] = Tag.objects.annotate(post_count=Count('post')).order_by('-post_count')
        return context

# ─────────────────────────────────────────
#  POST DETAIL — single post + comments
#  Corey's tutorial: PostDetailView ✓
#  Extra: comment form handled via post() override
# ─────────────────────────────────────────
class PostDetailView(DetailView):
    model = Post

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        context['comments'] = self.object.comments.select_related('author__profile')
        # We check like/bookmark state here so template can show correct button state
        if self.request.user.is_authenticated:
            context['is_liked'] = self.object.likes.filter(id=self.request.user.id).exists()
            context['is_bookmarked'] = self.object.bookmarks.filter(id=self.request.user.id).exists()
        else:
            context['is_liked'] = False
            context['is_bookmarked'] = False
        return context

    def post(self, request, *args, **kwargs):
        # Handle comment submission — only for logged-in users
        self.object = self.get_object()
        if not request.user.is_authenticated:
            messages.warning(request, 'Please login to comment.')
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment posted!')
        return redirect('post-detail', pk=self.object.pk)

# ─────────────────────────────────────────
#  CREATE POST
#  Corey's tutorial: PostCreateView with LoginRequiredMixin ✓
#  Extra: image field + tags
# ─────────────────────────────────────────
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['title', 'content', 'image', 'tags']

    def form_valid(self, form):
        # Attach the logged-in user as author BEFORE saving
        form.instance.author = self.request.user
        messages.success(self.request, 'Post published!')
        return super().form_valid(form)

# ─────────────────────────────────────────
#  UPDATE POST
#  Corey's tutorial: PostUpdateView with UserPassesTestMixin ✓
#  test_func() makes sure only the author can edit
# ─────────────────────────────────────────
class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ['title', 'content', 'image', 'tags']

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Post updated!')
        return super().form_valid(form)

    def test_func(self):
        # UserPassesTestMixin calls this — return False → 403 Forbidden
        post = self.get_object()
        return self.request.user == post.author

# ─────────────────────────────────────────
#  DELETE POST
#  Corey's tutorial: PostDeleteView with UserPassesTestMixin ✓
# ─────────────────────────────────────────
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    success_url = '/'

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

    def form_valid(self, form):
        messages.success(self.request, 'Post deleted.')
        return super().form_valid(form)

# ─────────────────────────────────────────
#  ABOUT PAGE — simple static page
#  Corey's tutorial: about view ✓
# ─────────────────────────────────────────
def about(request):
    return render(request, 'blog/about.html', {'title': 'About'})

# ─────────────────────────────────────────
#  SEARCH — extra feature
#  Q objects let us do OR queries across title + content
# ─────────────────────────────────────────
def search(request):
    query = request.GET.get('q', '').strip()
    posts = Post.objects.none()
    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(author__username__icontains=query)
        ).distinct().order_by('-date_posted')
    return render(request, 'blog/search_results.html', {
        'posts': posts,
        'query': query,
        'count': posts.count(),
    })

# ─────────────────────────────────────────
#  LIKE / UNLIKE — AJAX, returns JSON
#  No page reload — JavaScript updates button instantly
# ─────────────────────────────────────────
@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
        liked = False
    else:
        post.likes.add(request.user)
        liked = True
    return JsonResponse({'liked': liked, 'total_likes': post.total_likes()})

# ─────────────────────────────────────────
#  BOOKMARK / UNBOOKMARK — AJAX
# ─────────────────────────────────────────
@login_required
def bookmark_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.bookmarks.filter(id=request.user.id).exists():
        post.bookmarks.remove(request.user)
        bookmarked = False
    else:
        post.bookmarks.add(request.user)
        bookmarked = True
    return JsonResponse({'bookmarked': bookmarked})

# ─────────────────────────────────────────
#  DELETE COMMENT
#  Both comment author and post author can delete
# ─────────────────────────────────────────
@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.user == comment.author or request.user == comment.post.author:
        post_pk = comment.post.pk
        comment.delete()
        messages.success(request, 'Comment deleted.')
        return redirect('post-detail', pk=post_pk)
    messages.error(request, 'Permission denied.')
    return redirect('post-detail', pk=comment.post.pk)

# ─────────────────────────────────────────
#  BOOKMARKED POSTS — user's saved posts list
# ─────────────────────────────────────────
@login_required
def bookmarked_posts(request):
    posts = request.user.bookmarked_posts.order_by('-date_posted')
    return render(request, 'blog/bookmarked_posts.html', {'posts': posts})

# ─────────────────────────────────────────
#  CUSTOM ERROR PAGES
#  Django uses these when DEBUG=False
# ─────────────────────────────────────────
def handler404(request, exception):
    return render(request, '404.html', status=404)

def handler500(request):
    return render(request, '500.html', status=500)

def handler403(request, exception):
    return render(request, '403.html', status=403)
