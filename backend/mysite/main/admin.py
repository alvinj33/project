from django.contrib import admin

from .models import Author, ReadingListItem, Work


class WorkInline(admin.TabularInline):
    model = Work
    extra = 1


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "life_dates", "sort_order")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [WorkInline]


@admin.register(Work)
class WorkAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "source_name", "sort_order")
    list_filter = ("author",)
    search_fields = ("title", "author__name")


@admin.register(ReadingListItem)
class ReadingListItemAdmin(admin.ModelAdmin):
    list_display = ("user", "work", "added_at")
    list_select_related = ("user", "work", "work__author")
