

from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from news.views import home, detail, contact
from news.views import staff_dashboard, staff_list, staff_edit, staff_delete


    


urlpatterns = [
    path("admin/", admin.site.urls),
    path('', home, name='home_url'),
    path('article/<int:pk>/', detail, name='detail_url'),
    path('contact/', contact, name='contact_url'),
    # separate staff HTML admin panel (requires staff login)
    path('staff-panel/', staff_dashboard, name='staff_dashboard'),
    path('staff-panel/<str:model>/', staff_list, name='staff_list'),
    path('staff-panel/<str:model>/add/', staff_edit, name='staff_add'),
    path('staff-panel/<str:model>/edit/<int:pk>/', staff_edit, name='staff_edit'),
    path('staff-panel/<str:model>/delete/<int:pk>/', staff_delete, name='staff_delete'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

