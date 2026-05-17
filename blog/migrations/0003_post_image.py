from django.db import migrations, models


class Migration(migrations.Migration):
    # This migration adds the image field to the Post model
    # I needed a new migration because we changed the database structure

    dependencies = [
        ('blog', '0002_tags_likes_bookmarks_comments'),
    ]

    operations = [
        migrations.AddField(
            model_name='post',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='post_images/'),
        ),
    ]
