from django.shortcuts import render,redirect
from library_app.models import*

def authorPage(request):
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        biography=request.POST.get("biography")
        author_image=request.FILES.get("author_image")
        
        authorModel(
            name=name,
            email=email,
            biography=biography,
            author_image=author_image
        ).save()
        
    author=authorModel.objects.all()
    context={
        "author":author
    }
    return render (request,"author.html",context)
def authordelete(request,id):
    delete_data=authorModel.objects.get(id=id)
    delete_data.delete()
    return redirect("author")
def authoredit(request,id):
    author=authorModel.objects.all()
    author_edit=authorModel.objects.get(id=id)
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        biography=request.POST.get("biography")
        created_at=request.POST.get("created_at")
        new_image=request.FILES.get("new_image")
        old_image=request.POST.get("old_image")
        
        data=authorModel(
            id=id,
            name=name,
            email=email,
            biography=biography,
            created_at=created_at,
        
        )
        
        if new_image:
            data.author_image=new_image
        elif old_image:
            data.author_image=old_image
        
        data.save()
        return redirect("author")
    
    context={
        "author":author,
        "author_edit":author_edit
    }
    return render(request,"authoredit.html",context)

def categoryPage(request):
    if request.method=="POST":
        name=request.POST.get("name")
        
        categoryModel(
            name=name,
        ).save()
        
    category=categoryModel.objects.all()
    context={
        "category":category
    }
    return render (request,"category.html",context)
def categorydelete(request,id):
    delete_data=categoryModel.objects.get(id=id)
    delete_data.delete()
    return redirect("category")
def categoryedit(request,id):
    category=categoryModel.objects.all()
    category_edit=categoryModel.objects.get(id=id)
    if request.method=="POST":
        name=request.POST.get("name")
        
        categoryModel(
            id=id,
            name=name,
        ).save()
        return redirect("category")
    
    context={
        "category":category,
        "category_edit":category_edit
    }
    return render(request,"categoryedit.html",context)
def bookPage(request):
    book=bookModel.objects.all()
    if request.method=="POST":
        title=request.POST.get("title")
        description=request.POST.get("description")
        author=request.POST.get("author")
        categories=request.POST.get("categories")
        isbn=request.POST.get("isbn")
        published_date=request.POST.get("published_date")
        total_pages=request.POST.get("total_pages")
        price=request.POST.get("price")
        book_image=request.FILES.get("book_image")
        
        author_dm=authorModel.objects.get(id=author)
        category_dm=categoryModel.objects.get(id=categories)
        
        bookModel(
            title=title,
            description=description,
            author=author_dm,
            categories=category_dm,
            isbn=isbn,
            published_date=published_date,
            total_pages=total_pages,
            price=price,
            book_image=book_image
        ).save()
        
    title=bookModel.objects.values_list("title",flat=True).distinct()
    select_title=request.GET.get("title")
    if select_title:
        book=bookModel.objects.filter(title=select_title)
    
    author_data=authorModel.objects.all()
    category_data=categoryModel.objects.all()
    context={
        "title":title,
        "select_title":select_title,
        "book":book,
        "author_data":author_data,
        "category_data":category_data
    }
    return render (request,"book.html",context)
def bookdelete(request,id):
    delete_data=bookModel.objects.get(id=id)
    delete_data.delete()
    return redirect("book")
def bookedit(request,id):
    book=bookModel.objects.all()
    book_edit=bookModel.objects.get(id=id)
    if request.method=="POST":
        title=request.POST.get("title")
        description=request.POST.get("description")
        author=request.POST.get("author")
        categories=request.POST.get("categories")
        isbn=request.POST.get("isbn")
        published_date=request.POST.get("published_date")
        total_pages=request.POST.get("total_pages")
        price=request.POST.get("price")
        created_at=request.POST.get("created_at")
        new_image=request.FILES.get("new_image")
        old_image=request.POST.get("old_image")
        
        author_dm=authorModel.objects.get(id=author)
        category_dm=categoryModel.objects.get(id=categories)
        
        data=bookModel(
            id=id,
            title=title,
            description=description,
            author=author_dm,
            categories=category_dm,
            isbn=isbn,
            published_date=published_date,
            total_pages=total_pages,
            price=price,
            created_at=created_at,
        )
        
        if new_image:
            data.book_image = new_image
        elif old_image:
            data.book_image.name = old_image 
        
        
        data.save()
        return redirect("book")
    
    author_data=authorModel.objects.all()
    category_data=categoryModel.objects.all()
    context={
        "book_edit":book_edit,
        "book":book,
        "author_data":author_data,
        "category_data":category_data
    }
    return render (request,"bookedit.html",context)
def basePage(request):
    book=bookModel.objects.all()
    
    author_data=authorModel.objects.all()
    category_data=categoryModel.objects.all()
    context={
        "book":book,
        "author_data":author_data,
        "category_data":category_data
    }
    return render (request,"base.html",context)
