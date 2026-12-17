from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


def add_initial_library(apps, schema_editor):
    Author = apps.get_model("main", "Author")
    Work = apps.get_model("main", "Work")
    records = [
        {"name": "St. Cyril of Alexandria", "slug": "cyril-of-alexandria", "life_dates": "c. 376–444", "description": "A bishop and theologian remembered for his teaching on Christ and his commentary on Scripture.", "sort_order": 1, "works": [
            ("On the Unity of Christ", "https://svspress.com/on-the-unity-of-christ-st-cyril-of-alexandria/", "St Vladimir’s Seminary Press", "Translated by John Anthony McGuckin, Popular Patristics Series 13. Publisher page for the text and edition details."),
            ("Commentary on the Gospel of John", "https://adfonteslibrary.org/work-cyril-commentary-on-john", "Ad Fontes Library", "English translation by P. E. Pusey and Thomas Randell, based on the Oxford edition of Cyril’s Greek text; the digital page identifies the translation and edition history."),
            ("Letter to Nestorius", "https://www.newadvent.org/fathers/3810.htm", "New Advent: Acts of the Council of Ephesus", "Cyril’s letter is included in the Acts of the Council of Ephesus (431), in the Nicene and Post-Nicene Fathers collection."),
        ]},
        {"name": "St. Augustine of Hippo", "slug": "augustine-of-hippo", "life_dates": "354–430", "description": "A bishop of Hippo whose works include spiritual autobiography, theology, and biblical interpretation.", "sort_order": 2, "works": [
            ("Confessions", "https://www.newadvent.org/fathers/1101.htm", "New Advent: Nicene and Post-Nicene Fathers", "Translated by J. G. Pilkington, First Series, Volume 1 (1887)."),
            ("The City of God", "https://www.newadvent.org/fathers/1201.htm", "New Advent: Nicene and Post-Nicene Fathers", "Translated by Marcus Dods, First Series, Volume 2 (1887)."),
            ("On Christian Doctrine", "https://www.newadvent.org/fathers/1202.htm", "New Advent: Nicene and Post-Nicene Fathers", "Translated by James Shaw, First Series, Volume 2 (1887)."),
        ]},
        {"name": "St. Ignatius of Antioch", "slug": "ignatius-of-antioch", "life_dates": "c. 35–108", "description": "An early bishop whose surviving letters offer a witness to the Christian communities of his time.", "sort_order": 3, "works": [
            ("Letter to the Ephesians", "https://www.newadvent.org/fathers/0104.htm", "New Advent: Ante-Nicene Fathers", "Translated by Alexander Roberts and James Donaldson, Volume 1 (1885)."),
            ("Letter to the Romans", "https://www.newadvent.org/fathers/0107.htm", "New Advent: Ante-Nicene Fathers", "Translated by Alexander Roberts and James Donaldson, Volume 1 (1885)."),
            ("Letter to Polycarp", "https://www.newadvent.org/fathers/0110.htm", "New Advent: Ante-Nicene Fathers", "Translated by Alexander Roberts and James Donaldson, Volume 1 (1885)."),
        ]},
    ]
    for record in records:
        works = record.pop("works")
        author = Author.objects.create(**record)
        for order, (title, url, source_name, citation) in enumerate(works, start=1):
            Work.objects.create(author=author, title=title, source_url=url, source_name=source_name, citation=citation, sort_order=order)


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Author", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=140)),
            ("slug", models.SlugField(unique=True)),
            ("life_dates", models.CharField(blank=True, max_length=40)),
            ("description", models.TextField()),
            ("sort_order", models.PositiveSmallIntegerField(default=0)),
        ], options={"ordering": ["sort_order", "name"]}),
        migrations.CreateModel(name="Work", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=200)),
            ("source_url", models.URLField()),
            ("source_name", models.CharField(max_length=140)),
            ("citation", models.TextField()),
            ("sort_order", models.PositiveSmallIntegerField(default=0)),
            ("author", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="works", to="main.author")),
        ], options={"ordering": ["sort_order", "title"]}),
        migrations.CreateModel(name="ReadingListItem", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("added_at", models.DateTimeField(auto_now_add=True)),
            ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="reading_list", to=settings.AUTH_USER_MODEL)),
            ("work", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="saved_by", to="main.work")),
        ], options={"ordering": ["-added_at"]}),
        migrations.AddConstraint(model_name="readinglistitem", constraint=models.UniqueConstraint(fields=("user", "work"), name="unique_user_saved_work")),
        migrations.RunPython(add_initial_library, migrations.RunPython.noop),
    ]
