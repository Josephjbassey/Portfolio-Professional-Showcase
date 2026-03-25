from django.urls import path
from . import views

app_name = 'showcase'

urlpatterns = [
    path('', views.GalleryView.as_view(), name='gallery'),
    path('item/<int:pk>/', views.ItemDetailView.as_view(), name='item_detail'),
    path('item/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('item/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('contact/', views.submit_contact, name='contact'),
]
