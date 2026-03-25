from django.contrib import admin
from .models import MediaItem, Comment, Like, PortfolioProfile, SocialLink, Service, ContactMessage

class SocialLinkInline(admin.TabularInline):
    model = SocialLink
    extra = 1

@admin.register(PortfolioProfile)
class PortfolioProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'profession', 'email')
    inlines = [SocialLinkInline]

    def has_add_permission(self, request):
        if PortfolioProfile.objects.exists():
            return False
        return super().has_add_permission(request)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    ordering = ('order',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at', 'is_read', 'replied_at')
    list_filter = ('is_read', 'created_at', 'replied_at')
    readonly_fields = ('replied_at',)
    search_fields = ('name', 'email', 'message')

@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'updated_at')
    search_fields = ('title', 'description')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'item', 'created_at', 'is_testimonial')
    list_filter = ('is_testimonial',)
    search_fields = ('author_name', 'text')

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('item', 'session_key', 'created_at')
