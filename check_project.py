"""
Run this to verify everything is set up correctly:
    python check_project.py
"""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

print("\n" + "="*50)
print("  DJANGO BLOG — PROJECT HEALTH CHECK")
print("="*50)

errors = []
ok = []

# Check 1: Database tables
try:
    from blog.models import Post, Tag, Comment
    from users.models import Profile
    from django.contrib.auth.models import User
    ok.append("✅ All models imported OK")
except Exception as e:
    errors.append(f"❌ Model error: {e}")

# Check 2: Rayaghd user exists
try:
    user = User.objects.get(username='Rayaghd')
    ok.append(f"✅ User 'Rayaghd' exists (superuser={user.is_superuser})")
    try:
        profile = user.profile
        ok.append(f"✅ Rayaghd profile exists (image={profile.image})")
    except Exception as e:
        errors.append(f"❌ Profile missing for Rayaghd: {e}")
except User.DoesNotExist:
    errors.append("❌ User 'Rayaghd' not found — run: python create_rayaghd.py")

# Check 3: Posts
post_count = Post.objects.count()
ok.append(f"✅ Posts in database: {post_count}")

# Check 4: Tags
tag_count = Tag.objects.count()
ok.append(f"✅ Tags in database: {tag_count}")
if tag_count == 0:
    errors.append("⚠️  No tags yet — go to /admin/ and add some tags")

# Check 5: Media folder
import os
from django.conf import settings
if os.path.exists(os.path.join(settings.MEDIA_ROOT, 'default.jpg')):
    ok.append("✅ default.jpg profile image exists")
else:
    errors.append("❌ media/default.jpg missing — new users will get image errors")

# Check 6: Email settings
email_backend = settings.EMAIL_BACKEND
if 'smtp' in email_backend:
    if 'YOUR_GMAIL' in settings.EMAIL_HOST_USER:
        errors.append("⚠️  Gmail not configured yet — edit settings.py with your Gmail + App Password")
    else:
        ok.append(f"✅ Gmail configured: {settings.EMAIL_HOST_USER}")
else:
    ok.append("✅ Email: console backend (prints to terminal)")

# Check 7: Static files
css_path = os.path.join(BASE_DIR := str(settings.BASE_DIR), 'blog', 'static', 'blog', 'main.css')
if os.path.exists(css_path):
    ok.append("✅ main.css exists")
else:
    errors.append("❌ main.css missing")

print("\n📋 RESULTS:")
for msg in ok:
    print(f"  {msg}")

if errors:
    print("\n⚠️  ISSUES TO FIX:")
    for msg in errors:
        print(f"  {msg}")
else:
    print("\n🎉 Everything looks great!")

print("\n📌 QUICK LINKS (server must be running):")
print("  Home:       http://127.0.0.1:8000/")
print("  Login:      http://127.0.0.1:8000/login/")
print("  Register:   http://127.0.0.1:8000/register/")
print("  New Post:   http://127.0.0.1:8000/post/new/")
print("  Profile:    http://127.0.0.1:8000/profile/")
print("  Admin:      http://127.0.0.1:8000/admin/")
print("  Search:     http://127.0.0.1:8000/search/?q=test")
print("  Bookmarks:  http://127.0.0.1:8000/bookmarks/")
print("="*50 + "\n")
