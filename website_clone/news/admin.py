from django.contrib import admin
from .models import Category, NewsArticle, Contact, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	list_display = ('name',)
	search_fields = ('name',)


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
	list_display = ('title', 'category', 'published_at')
	list_filter = ('category', 'published_at')
	search_fields = ('title', 'content')
	date_hierarchy = 'published_at'


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
	list_display = ('name', 'email', 'subject', 'created_at', 'handled')
	list_filter = ('handled', 'created_at')
	search_fields = ('name', 'email', 'subject', 'message')
	actions = ['mark_handled', 'mark_unhandled']

	def mark_handled(self, request, queryset):
		updated = queryset.update(handled=True)
		self.message_user(request, f"Marked {updated} contact(s) as handled.")
	mark_handled.short_description = "Mark selected contacts as handled"

	def mark_unhandled(self, request, queryset):
		updated = queryset.update(handled=False)
		self.message_user(request, f"Marked {updated} contact(s) as not handled.")
	mark_unhandled.short_description = "Mark selected contacts as not handled"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
	list_display = ('article', 'name', 'created_at', 'approved')
	list_filter = ('approved', 'created_at', 'article__category')
	search_fields = ('name', 'email', 'body', 'article__title')
	actions = ['approve_comments', 'reject_comments']

	def approve_comments(self, request, queryset):
		updated = queryset.update(approved=True)
		self.message_user(request, f"Approved {updated} comment(s).")
	approve_comments.short_description = "Mark selected comments as approved"

	def reject_comments(self, request, queryset):
		updated = queryset.update(approved=False)
		self.message_user(request, f"Marked {updated} comment(s) as not approved.")
	reject_comments.short_description = "Mark selected comments as not approved"
