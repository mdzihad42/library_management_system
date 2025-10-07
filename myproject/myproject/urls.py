
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from myproject.views import*


urlpatterns = [
    path('admin/', admin.site.urls),
    path('author/',authorPage,name="author"),
    path('authordelete/<int:id>',authordelete,name="authordelete"),
    path('authoredit/<int:id>',authoredit,name="authoredit"),
    path('category/',categoryPage,name="category"),
    path('categorydelete/<int:id>',categorydelete,name="categorydelete"),
    path('categoryedit/<int:id>',categoryedit,name="categoryedit"),
    path('book/',bookPage,name="book"),
    path('bookdelete/<int:id>',bookdelete,name="bookdelete"),
    path('bookedit/<int:id>',bookedit,name="bookedit"),
    path('',basePage,name="base"),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
