"""Home page by animal: renamed sections keep their data, «about» text moves into «why Animal Planet»."""
from django.core.validators import MaxValueValidator, MinValueValidator
import django.db.models.deletion
import wagtail.fields
from django.db import migrations, models
from django.utils.html import strip_tags


def about_into_why(apps, schema_editor):
    HomePage = apps.get_model("pages", "HomePage")
    for page in HomePage.objects.all():
        changed = False
        if not page.why_title and page.about_title:
            page.why_title, changed = page.about_title, True
        if not page.why_text and page.about_text:
            page.why_text, changed = strip_tags(page.about_text).strip(), True
        if changed:
            page.save(update_fields=["why_title", "why_text"])


class Migration(migrations.Migration):

    dependencies = [
        ("pages", "0001_initial"),
        ("wagtailcore", "0097_baselogentry_uuid_action_timestamp_indexes"),
    ]

    operations = [
        migrations.RenameField("homepage", "intro_title", "why_title"),
        migrations.RenameField("homepage", "intro_text", "why_text"),
        migrations.RenameField("homepage", "show_categories", "show_animals"),
        migrations.RenameField("homepage", "show_promos", "show_feed"),
        migrations.RunPython(about_into_why, migrations.RunPython.noop),
        migrations.RemoveField("homepage", "about_title"),
        migrations.RemoveField("homepage", "about_text"),
        migrations.RemoveField("homepage", "about_image"),
        migrations.RemoveField("homepage", "show_news"),
        migrations.RemoveField("homepage", "hero_button_text"),
        migrations.RemoveField("homepage", "hero_button_page"),
        migrations.AddField(
            model_name="homepage",
            name="animals_title",
            field=models.CharField(blank=True, help_text="Пусто — «Для кого покупаем?»", max_length=120,
                                   verbose_name="Заголовок"),
        ),
        migrations.AddField(
            model_name="homepage",
            name="feed_count",
            field=models.PositiveSmallIntegerField(default=5, help_text="Вместе с главной акцией, 2–9",
                                                   validators=[MinValueValidator(2), MaxValueValidator(9)],
                                                   verbose_name="Сколько карточек в ленте"),
        ),
        migrations.AlterField(
            model_name="homepage",
            name="about_page",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="+",
                to="wagtailcore.page",
                verbose_name="Ссылка «О компании»",
            ),
        ),
        migrations.AlterField(
            model_name="homepage",
            name="hero_photos",
            field=wagtail.fields.StreamField(
                [("photo", 0)],
                blank=True,
                block_lookup={
                    0: (
                        "wagtail.images.blocks.ImageChooserBlock",
                        (),
                        {"label": "Фото"},
                    )
                },
                help_text="Необязательно. Без фото на первом экране — жираф-маскот",
                verbose_name="Фото (до 3, коллаж)",
            ),
        ),
        migrations.AlterField(
            model_name="homepage",
            name="show_animals",
            field=models.BooleanField(
                default=True, verbose_name="Показывать «Для кого покупаем?»"
            ),
        ),
        migrations.AlterField(
            model_name="homepage",
            name="show_feed",
            field=models.BooleanField(
                default=True, verbose_name="Показывать акции и новости"
            ),
        ),
        migrations.AlterField(
            model_name="homepage",
            name="show_services",
            field=models.BooleanField(
                default=True, verbose_name="Показывать «Приложение и бонусы»"
            ),
        ),
        migrations.AlterField(
            model_name="homepage",
            name="why_title",
            field=models.CharField(
                blank=True,
                help_text="Пусто — «Почему Animal Planet»",
                max_length=160,
                verbose_name="Заголовок",
            ),
        ),
    ]
