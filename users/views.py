from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm


def register(request):
    # Redirect logged-in users away from register page
    if request.user.is_authenticated:
        return redirect('blog-home')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            # Auto-login right after register — much better UX
            login(request, user)
            messages.success(request, f'Welcome to Django Blog, {username}! 🎉')
            return redirect('blog-home')
        else:
            # Show what went wrong
            messages.error(request, 'Please fix the errors below.')
    else:
        form = UserRegisterForm()

    return render(request, 'users/register.html', {'form': form, 'title': 'Register'})


@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    from blog.models import Post
    user_posts = Post.objects.filter(author=request.user).order_by('-date_posted')[:5]
    bookmarked = request.user.bookmarked_posts.order_by('-date_posted')[:5]

    return render(request, 'users/profile.html', {
        'u_form': u_form,
        'p_form': p_form,
        'title': 'Profile',
        'user_posts': user_posts,
        'bookmarked': bookmarked,
    })
