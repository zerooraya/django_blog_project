from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse
from PIL import Image


# I added Tag so users can organize posts by topic — makes browsing way easier
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    # slug is the URL-friendly version, e.g. "python-tips" instead of "Python Tips"
    slug = models.SlugField(max_length=50, unique=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('posts-by-tag', kwargs={'slug': self.slug})


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    # Every post belongs to a user — if user deleted, delete their posts too
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # I added this so posts can have a cover photo — looks much better in the feed
    # blank/null=True because old posts won't have an image and that's fine
    image = models.ImageField(upload_to='post_images/', blank=True, null=True)

    # One post can have many tags, one tag can be on many posts
    tags = models.ManyToManyField(Tag, blank=True)

    # Likes — ManyToMany so we know WHICH users liked it, not just the count
    likes = models.ManyToManyField(User, related_name='liked_posts', blank=True)

    # Bookmarks — user can save posts to read later
    bookmarks = models.ManyToManyField(User, related_name='bookmarked_posts', blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        # Django needs this to redirect after creating/editing a post
        return reverse('post-detail', kwargs={'pk': self.pk})

    def total_likes(self):
        return self.likes.count()

    def total_comments(self):
        return self.comments.count()

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Resize if too big — saves storage and loads faster
        if self.image:
            try:
                img = Image.open(self.image.path)
                if img.height > 800 or img.width > 1200:
                    img.thumbnail((1200, 800))
                    img.save(self.image.path)
            except Exception:
                pass


class Comment(models.Model):
    # Delete the post = delete its comments too
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'Comment by {self.author.username} on {self.post.title}'

    class Meta:
        # Oldest first so conversations make sense
        ordering = ['date_posted']
