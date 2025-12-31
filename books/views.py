from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    MonthArchiveView
)
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Author,Book,Tag, Category,Department,Subject,Publisher,NavItem,BookIssue
# Create your views here.
def firstpage(request):
    authors=Author.objects.all()
    return render(request,'sitemaintenance.html',{'authors':authors})

def frontpage(request):
    books=Book.objects.values('title').distinct()
    latest_books=Book.objects.all().select_related('author').order_by('-id')[:6]
    allbooks=Book.objects.all().select_related('author').order_by('-id')
    books=Book.objects.all().select_related('author').order_by('-id')[:10]
    issued_books=BookIssue.objects.all().order_by('-id')[:15]
    publications=Book.objects.all().select_related('author').order_by('-id')[:6]
    authors=Author.objects.all()
    navitems=NavItem.objects.all()
    departments=Department.objects.all()
    publishers=Publisher.objects.all()
    subjects=Subject.objects.all()
    categories=Category.objects.all()
    tags=Tag.objects.all()
        
    context = {
          'allbooks':allbooks,
          'latest_books':latest_books,
          'books':books,
          'issued_books':issued_books,
          'publications':publications,
          'authors':authors,
          'navitems':navitems,
          'departments':departments,
          'publishers':publishers,
          'categories':categories,
          'subjects':subjects,
          'tags':tags,
         }
    return render(request,'frontpage/homepage.html',context=context)




   
class bookdetails(DetailView):
    model = Book
    template_name = "books/bookdetails.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        pk = self.kwargs["pk"]
        bookdetails=get_object_or_404(Book, pk=pk)
        latest_books=Book.objects.all().select_related('author').order_by('-id')[:6]
        allbooks=Book.objects.all().select_related('author').order_by('-id')
        books=Book.objects.all().select_related('author').order_by('-id')[:10]
        authors=Author.objects.all()
        navitems=NavItem.objects.all()
        departments=Department.objects.all()
        publishers=Publisher.objects.all()
        subjects=Subject.objects.all()
        related_books = Book.objects.filter(category__in=bookdetails.category.all()).distinct()
        categories=Category.objects.all()
        tags=Tag.objects.all()
        
        context = {
          'allbooks':allbooks,
          'latest_books':latest_books,
          'bookdetails':bookdetails,
          'related_books':related_books,
          'authors':authors,
          'navitems':navitems,
          'departments':departments,
          'publishers':publishers,
          'categories':categories,
          'subjects':subjects,
          'tags':tags,
         }
        return context
    
class ReadEbook(DetailView):
    model = Book
    template_name = "books/readebook.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        pk = self.kwargs["pk"]
        bookdetails=get_object_or_404(Book, pk=pk)
        latest_books=Book.objects.all().select_related('author').order_by('-id')[:6]
        allbooks=Book.objects.all().select_related('author').order_by('-id')
        books=Book.objects.all().select_related('author').order_by('-id')[:10]
        authors=Author.objects.all()
        navitems=NavItem.objects.all()
        departments=Department.objects.all()
        publishers=Publisher.objects.all()
        subjects=Subject.objects.all()
        related_books = Book.objects.filter(category__in=bookdetails.category.all()).distinct()
        categories=Category.objects.all()
        tags=Tag.objects.all()
        
        context = {
          'allbooks':allbooks,
          'latest_books':latest_books,
          'bookdetails':bookdetails,
          'related_books':related_books,
          'authors':authors,
          'navitems':navitems,
          'departments':departments,
          'publishers':publishers,
          'categories':categories,
          'subjects':subjects,
          'tags':tags,
         }
        return context





def showMultiple(request, type, id):
    books=Book.objects.all().select_related('author').order_by('-id')[:7]
    categories=Category.objects.all()
    tags=Tag.objects.all()
    authors=Author.objects.all()
    navitems=NavItem.objects.all()
    departments=Department.objects.all()
    publishers=Publisher.objects.all()
    subjects=Subject.objects.all()
    if type in 'category':
        allbooks = Book.objects.filter(category__id=id).order_by('-id').distinct()
    elif type in 'tag':
        allbooks = Book.objects.filter(tag__id=id).order_by('-id').distinct()
    elif type in 'publisher':
        allbooks = Book.objects.filter(publisher__id=id).order_by('-id').distinct()
    elif type in 'author':
        allbooks = Book.objects.filter(author__id=id).order_by('-id').distinct()
    elif type in 'department':
        allbooks = Book.objects.filter(department__id=id).order_by('-id').distinct()
    elif type in 'subject':
        allbooks = Book.objects.filter(subject__id=id).order_by('-id').distinct()
        
    page = request.GET.get('page', 1)
    paginator = Paginator(allbooks, 3)
    try:
         allbooks = paginator.page(page)
    except PageNotAnInteger:
         allbooks = paginator.page(1)
    except EmptyPage:
         allbooks = paginator.page(paginator.num_pages)    

    
    context = {
          'allbooks':allbooks,
          'books': books,
          'authors':authors,
          'navitems':navitems,
          'departments':departments,
          'publishers':publishers,
          'categories':categories,
          'subjects':subjects,
          'tags':tags,
          'type':type,
          'id':id,


     }
    return render(request,'books/booklist2.html',context=context)

def booklist(request):
    return render(request,'books/booklist.html')