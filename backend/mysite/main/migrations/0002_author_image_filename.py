from django.db import migrations, models


def assign_portraits(apps, schema_editor):
    Author = apps.get_model("main", "Author")
    portraits = {
        "cyril-of-alexandria": "st-cyril.jpg",
        "augustine-of-hippo": "st-augustine.jpeg",
        "ignatius-of-antioch": "st-ignatius.jpg",
    }
    for slug, filename in portraits.items():
        Author.objects.filter(slug=slug).update(image_filename=filename)


class Migration(migrations.Migration):
    dependencies = [("main", "0001_initial")]
    operations = [
        migrations.AddField(
            model_name="author",
            name="image_filename",
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.RunPython(assign_portraits, migrations.RunPython.noop),
    ]
