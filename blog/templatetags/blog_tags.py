from django import template
from blog.models import Post, Tag

register = template.Library()


@register.simple_tag
def get_tags():
    return Tag.objects.all()


@register.simple_tag
def get_recent_posts():
    return Post.objects.order_by('-date_posted')[:5]
