from django.views.generic import ListView, DetailView
from django.http import JsonResponse, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST
from django.template.loader import render_to_string
from .models import MediaItem, Like, Comment

class GalleryView(ListView):
    model = MediaItem
    template_name = 'showcase/gallery.html'
    context_object_name = 'items'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from .models import PortfolioProfile, Service
        context['profile'] = PortfolioProfile.objects.first()
        if context['profile']:
            context['social_links'] = context['profile'].social_links.all()
        else:
            context['social_links'] = []
        context['services'] = Service.objects.all()
        context['testimonials'] = Comment.objects.filter(is_testimonial=True).order_by('-created_at')[:5]
        return context

class ItemDetailView(DetailView):
    model = MediaItem
    template_name = 'showcase/detail.html'
    context_object_name = 'item'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        liked = False
        if self.request.session.session_key:
            liked = Like.objects.filter(item=self.object, session_key=self.request.session.session_key).exists()
        context['liked'] = liked
        return context

@require_POST
def toggle_like(request, pk):
    item = get_object_or_404(MediaItem, pk=pk)
    
    if not request.session.session_key:
        request.session.create()
    request.session['has_interacted'] = True
    session_key = request.session.session_key

    like, created = Like.objects.get_or_create(item=item, session_key=session_key)
    
    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    context = {
        'item': item,
        'liked': liked
    }
    return render(request, 'showcase/_like_button.html', context)

@require_POST
def add_comment(request, pk):
    item = get_object_or_404(MediaItem, pk=pk)
    author_name = request.POST.get('author_name', 'Anonymous')
    text = request.POST.get('text', '').strip()
    
    if text:
        Comment.objects.create(item=item, author_name=author_name, text=text)
        
    comments = item.comments.all()
    return render(request, 'showcase/_comment_list.html', {'item': item})

@require_POST
def submit_contact(request):
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    message = request.POST.get('message', '').strip()
    
    if name and email and message:
        from .models import ContactMessage
        ContactMessage.objects.create(name=name, email=email, message=message)
        return HttpResponse('<div class="p-4 bg-green-500/10 border border-green-500/50 text-green-400 rounded-xl text-center font-medium animate-fadeUp">Thanks for reaching out! I will get back to you soon.</div>')
    return HttpResponse('<div class="p-4 bg-red-500/10 border border-red-500/50 text-red-400 rounded-xl text-center font-medium animate-fadeUp">Please fill out all fields.</div>')

