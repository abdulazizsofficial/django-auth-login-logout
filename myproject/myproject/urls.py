
from django.contrib import admin
from django.urls import path
from  productapp.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signuppage/',signuppage,name='signuppage'),
    path('',Loginpage,name='Loginpage'),
    path('Logoutpage/',Logoutpage,name='Logoutpage'),
    path('HomePage/',HomePage,name='HomePage'),
    path('ProductList/',ProductList,name='ProductList'),
    path('ProductAdd/',ProductAdd,name='ProductAdd'),
    path('ProductEdit/<int:id>',ProductEdit,name='ProductEdit'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
