# Django Blog Platform

A modern Django blogging platform where users can write, share, and discover posts across topics. Features a premium glassmorphism UI with animated mesh backgrounds, full dark mode, AJAX likes & bookmarks, tag-based browsing, comments, and a post approval flow.

---

## Project Overview

This platform allows registered users to create and publish blog posts with cover images, tags, and rich content. Readers can like, bookmark, comment, and search posts. The site features a dark-academia-meets-glassmorphism aesthetic with animated mesh backgrounds, Unsplash photo heroes on every page, floating ambient orbs, dark mode support, and a fully responsive layout.

---

## Screenshots

### Home Page
![Home Page](screenshotshome.png)

### Post Detail Page
![Post Detail](screenshotspost_detail.png)

### Login Page
![Login Page](screenshotslogin.png)

---

## Features

- **User registration, login, and logout**
- **Post creation** — title, content, cover image, and tags
- **5 browseable topics** via django-taggit tag system
- **AJAX likes & bookmarks** — no page reload
- **Comments** — post and delete comments; authors can delete any comment on their post
- **Search** — full-text search across title and content
- **Filter by tag** — dedicated tag pages
- **User profile page** — avatar, bio, location, website, post history, saved posts
- **Dark / light mode toggle** — saved to localStorage, respects system preference
- **Reading progress bar** — fills as you scroll through a post
- **Keyboard shortcuts** — `/` focuses search, `Esc` clears it
- **Share buttons** — Twitter/X share and copy-link on every post
- **Responsive design** — works on all screen sizes

---

## How to Run the Project

### 1. Prerequisites

- Python 3.10 or higher
- pip

### 2. Clone or Extract the Project

```bash
# If cloning from GitHub:
git clone https://github.com/YOUR_USERNAME/django_blog_project.git
cd django_blog_project

# Or if you have the zip:
unzip django_blog.zip
cd django_blog_project
```

### 3. Create and Activate a Virtual Environment (Recommended)

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# macOS / Linux:
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install django pillow django-crispy-forms crispy-bootstrap5 django-taggit
```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to set a username, email, and password. This account can access the Django admin panel.

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser at: **http://127.0.0.1:8000/**

> **Windows users:** You can also double-click `START.bat` to launch the server automatically.

---

## Application Pages

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Latest posts + hero banner for guests |
| Register | `/register/` | Create a new account |
| Login | `/login/` | Sign in |
| Logout | `/logout/` (POST) | Sign out |
| Post Detail | `/post/<id>/` | Full post, comments, like & bookmark |
| Create Post | `/post/new/` | Submit a new post (login required) |
| Edit Post | `/post/<id>/update/` | Edit your own post |
| Delete Post | `/post/<id>/delete/` | Delete your own post |
| User Posts | `/user/<username>/` | All posts by a specific user |
| Tag Posts | `/tag/<slug>/` | Posts filtered by tag |
| Search | `/search/` | Full-text search results |
| Bookmarks | `/bookmarks/` | Your saved posts (login required) |
| Profile | `/profile/` | Edit profile, view post & bookmark history |
| About | `/about/` | Platform info and tech stack |
| Admin | `/admin/` | Django admin panel (superuser only) |

---

## Admin Access

- Log in with the superuser account created in step 6.
- Visit `/admin/` to manage users, posts, comments, and tags.
- The navbar shows extra controls (edit/delete) for post authors when viewing their own content.

---

## Project Structure

```
django_blog_project/
├── blog/                        # Main blog app
│   ├── migrations/
│   ├── static/blog/
│   │   └── main.css             # All custom styles (glassmorphism + mesh background)
│   ├── templates/blog/
│   │   ├── base.html            # Navbar, sidebar, footer, JS, FAB, back-to-top
│   │   ├── home.html            # Post feed with hero banner
│   │   ├── about.html           # About page with feature cards
│   │   ├── post_detail.html     # Full post, likes, bookmarks, comments, share
│   │   ├── post_form.html       # Create / edit post form
│   │   ├── post_confirm_delete.html
│   │   ├── user_posts.html      # Author post list
│   │   ├── search_results.html  # Search results
│   │   ├── bookmarked_posts.html
│   │   └── tag_posts.html       # Posts filtered by tag
│   ├── templatetags/
│   │   └── blog_tags.py         # get_tags, get_recent_posts
│   ├── models.py                # Post, Comment
│   ├── views.py                 # CBVs + AJAX like/bookmark endpoints
│   ├── forms.py                 # PostForm, CommentForm
│   ├── urls.py
│   └── admin.py
├── users/                       # Auth and profile app
│   ├── migrations/
│   ├── templates/users/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile.html
│   │   ├── logout.html
│   │   └── password_reset*.html
│   ├── models.py                # Profile (bio, location, website, image)
│   ├── forms.py
│   ├── views.py
│   └── signals.py               # Auto-create Profile on user registration
├── iotapp/                      # IoT integration app (supplementary)
├── core/                        # Core utilities / shared app
├── django_project/
│   ├── settings.py
│   └── urls.py
├── media/
│   └── default.jpg              # Default profile avatar
├── screenshotshome.png
├── screenshotspost_detail.png
├── screenshotslogin.png
├── requirements.txt
├── manage.py
├── START.bat                    # Windows quick-launch script
└── README.md
```

---

## Database Models

### Post
| Field | Type | Description |
|-------|------|-------------|
| `title` | CharField | Post title |
| `content` | TextField | Post body |
| `image` | ImageField | Optional cover image |
| `author` | ForeignKey → User | Post author |
| `date_posted` | DateTimeField | Publication timestamp |
| `tags` | TaggableManager | django-taggit tags |
| `likes` | ManyToManyField → User | Users who liked the post |
| `bookmarks` | ManyToManyField → User | Users who bookmarked the post |

### Comment
| Field | Type | Description |
|-------|------|-------------|
| `post` | ForeignKey → Post | Parent post |
| `author` | ForeignKey → User | Comment author |
| `content` | TextField | Comment body |
| `date_posted` | DateTimeField | Comment timestamp |

### Profile
| Field | Type | Description |
|-------|------|-------------|
| `user` | OneToOneField → User | Linked user account |
| `image` | ImageField | Profile avatar |
| `bio` | TextField | Optional biography |
| `location` | CharField | Optional location |
| `website` | URLField | Optional personal website |

---

## Technology Stack

| Technology | Usage |
|------------|-------|
| Python 3.x | Backend language |
| Django 4.x | Web framework |
| SQLite | Database |
| HTML5 / CSS3 | Templates and styling |
| JavaScript (Vanilla) | Dark mode, progress bar, AJAX, shortcuts |
| Bootstrap 5.3 | Layout and UI components |
| Bootstrap Icons | Icon set |
| Google Fonts | Inter + Playfair Display |
| Unsplash (CDN) | Hero photography on every page |
| django-taggit | Tag system |
| django-crispy-forms + crispy-bootstrap5 | Styled forms |
| Pillow | Image processing |

---

## UI & Design Highlights

- **Mesh gradient background** — six-point radial mesh with three slow-drifting ambient orbs (CSS-only, GPU-accelerated)
- **Glassmorphism cards** — frosted-glass post cards, sidebar cards, and form panels with backdrop blur
- **Page hero images** — every page has a full-width Unsplash photo with gradient overlay, badge, and title
- **Animated post cards** — staggered `fadeInUp` entrance animations on the home feed
- **Reading progress bar** — gradient bar at the top of the viewport that fills as you scroll
- **Floating Action Button** — persistent "write" shortcut in the bottom-right for logged-in users
- **Dark mode** — deep-blue mesh gradients tuned specifically for dark backgrounds

| Page | Hero Image Theme |
|------|-----------------|
| Home (guest) | Blogging workspace |
| About | Books / writing desk |
| Post Detail (no cover) | Writing desk fallback |
| User Posts | Author at desk |
| Search Results | Notebook & pen |
| Bookmarked Posts | Library books |
| Tag Posts | Mountain landscape |
| Profile | Portrait / workspace |
| Login | Light abstract |
| Register | Office / teamwork |
| Create / Edit Post | Writing quill |
| Delete Post | Red warning |

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `/` | Focus the search bar |
| `Esc` | Clear and blur the search bar |

---

## Notes

- The database file (`db.sqlite3`) is included with sample data. If you want a clean start, delete it and re-run migrations.
- Static files are served by Django's development server (`DEBUG=True`). For production, run `python manage.py collectstatic`.
- Hero images load from Unsplash CDN — an internet connection is required to display them.
- Profile avatars are stored in the `media/` folder; `default.jpg` is used when no avatar is uploaded.
