from django.db import models

class PortfolioProfile(models.Model):
    name = models.CharField(max_length=100, default="Creative Professional")
    profession = models.CharField(max_length=100, default="Designer & Developer")
    bio = models.TextField(default="Welcome to my portfolio.")
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    
    def save(self, *args, **kwargs):
        if not self.pk and PortfolioProfile.objects.exists():
            return # Prevent creating a new row if one already exists
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name

class SocialLink(models.Model):
    profile = models.ForeignKey(PortfolioProfile, on_delete=models.CASCADE, related_name='social_links', null=True)
    platform_name = models.CharField(max_length=50)
    handle = models.CharField(max_length=100, default='@', help_text="e.g. @yourhandle")
    icon_svg = models.TextField(blank=True, help_text="Raw SVG code for the icon")
    
    def save(self, *args, **kwargs):
        if not self.icon_svg:
            from .utils import SOCIAL_ICONS
            name_lower = self.platform_name.lower()
            for key, icon in SOCIAL_ICONS.items():
                if key in name_lower:
                    self.icon_svg = icon
                    break
        super().save(*args, **kwargs)
        
    @property
    def platform_url(self):
        handle_clean = self.handle.lstrip('@')
        name_lower = self.platform_name.lower()
        
        if 'twitter' in name_lower or name_lower == 'x':
            return f"https://twitter.com/{handle_clean}"
        elif 'github' in name_lower:
            return f"https://github.com/{handle_clean}"
        elif 'linkedin' in name_lower:
            return f"https://linkedin.com/in/{handle_clean}"
        elif 'instagram' in name_lower:
            return f"https://instagram.com/{handle_clean}"
        elif 'youtube' in name_lower:
            return f"https://youtube.com/@{handle_clean}"
        elif 'facebook' in name_lower:
            return f"https://facebook.com/{handle_clean}"
        elif 'tiktok' in name_lower:
            return f"https://tiktok.com/@{handle_clean}"
        return f"https://{name_lower}.com/{handle_clean}"
        
    def __str__(self):
        return self.platform_name

class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon_svg = models.TextField(blank=True, help_text="Raw SVG code for the icon")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']

    def save(self, *args, **kwargs):
        if not self.icon_svg:
            from .utils import SERVICE_ICONS
            title_lower = self.title.lower()
            for key, icon in SERVICE_ICONS.items():
                if key in title_lower:
                    self.icon_svg = icon
                    break
            else:
                self.icon_svg = SERVICE_ICONS.get('default', '')
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    reply = models.TextField(blank=True, help_text="Type a reply here and save to send an email to the user.")
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    replied_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        from django.core.mail import send_mail
        from django.utils import timezone
        from django.conf import settings
        
        # Check if we are adding a reply to an existing message
        if self.pk:
            orig = ContactMessage.objects.get(pk=self.pk)
            if self.reply and not orig.reply:
                # Send the email
                send_mail(
                    subject=f"Re: Your message to {settings.DEFAULT_FROM_EMAIL}",
                    message=f"{self.reply}\n\n--- Original Message from {self.name} ---\n{self.message}",
                    from_email=None, 
                    recipient_list=[self.email],
                    fail_silently=True,
                )
                self.replied_at = timezone.now()
                self.is_read = True # Mark as read if replied
                
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Message from {self.name}"

class MediaItem(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    media_file = models.FileField(upload_to='portfolio_media/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title

    @property
    def total_likes(self):
        return self.likes.count()

class Comment(models.Model):
    item = models.ForeignKey(MediaItem, on_delete=models.CASCADE, related_name='comments', null=True, blank=True)
    author_name = models.CharField(max_length=100, default="Anonymous")
    text = models.TextField()
    is_testimonial = models.BooleanField(default=False, help_text="Check this to feature this comment as a testimonial on the homepage")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        if self.item:
            return f"Comment by {self.author_name} on {self.item.title}"
        return f"Testimonial by {self.author_name}"

class Like(models.Model):
    item = models.ForeignKey(MediaItem, on_delete=models.CASCADE, related_name='likes')
    session_key = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('item', 'session_key')

    def __str__(self):
        return f"Like on {self.item.title}"
