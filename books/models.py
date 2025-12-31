from django.db import models
from datetime import date
from django.db import models
from django.conf import settings
from django.urls import reverse
from django.utils.html import format_html
from django.template.defaultfilters import slugify,escape
import random
import string
from django.conf import settings
from django.utils.timezone import now

# Create your models here.

class Category(models.Model):
    name=models.CharField(max_length=100,unique=True)
    
    def __str__(self):
        return self.name

class Tag(models.Model):
    name=models.CharField(max_length=100,unique=True)
    
    def __str__(self):
        return self.name

class Subject(models.Model):
    serial=models.CharField(max_length=10,default=10)
    name=models.CharField(max_length=100,unique=True)
    code=models.CharField(max_length=20, null=True,blank=True)
    class Meta:
        ordering = ['serial']
    def __str__(self):
        return self.name

class NavElement(models.Model):
    serial=models.CharField(max_length=10,default=10)
    head=models.CharField(max_length=100,unique=True)
    subject=models.ManyToManyField(Subject, null=True,blank=True)
    class Meta:
        ordering = ['serial']
    def __str__(self):
        return self.head

class NavItem(models.Model):
    serial=models.CharField(max_length=10,default=10)
    name=models.CharField(max_length=100,unique=True)
    navelement=models.ManyToManyField(NavElement, null=True,blank=True)
    image=models.ImageField(upload_to='media/',blank=True,null=True)
    class Meta:
        ordering = ['serial']
    def __str__(self):
        return self.name


    
    
class Department(models.Model):
    serial=models.CharField(max_length=10,default=10)
    name=models.CharField(max_length=100,unique=True)
    code=models.CharField(max_length=20, null=True,blank=True)
    class Meta:
        ordering = ['serial']
    def __str__(self):
        return self.name

class Publisher(models.Model):
    serial=models.CharField(max_length=10,default=10)
    name=models.CharField(max_length=100,unique=True)
    address=models.TextField(null=True,blank=True)
    image=models.ImageField(upload_to='media/',blank=True,null=True)
    class Meta:
        ordering = ['serial']
    def __str__(self):
        return self.name
    
    
class Author(models.Model):
    serial=models.CharField(max_length=10,default=10)
    name=models.CharField(max_length=100)
    surname=models.CharField(max_length=100,blank=True,null=True)
    pen_name=models.CharField(max_length=100,blank=True,null=True)
    country=models.CharField(max_length=100,blank=True,null=True)
    image=models.ImageField(upload_to='media/',blank=True,null=True)
    class Meta:
        ordering = ['serial']
    def __str__(self):
        return self.name

class Book(models.Model):
    title=models.CharField(max_length=100)
    subtitle=models.CharField(max_length=100)
    accession_no=models.CharField(max_length=100)
    author = models.ForeignKey(Author, null=True, blank=True, on_delete=models.CASCADE)
    category = models.ManyToManyField(Category, null=True, blank=True,)
    tag = models.ManyToManyField(Tag, null=True, blank=True,)
    entry_date=models.DateField()
    edition=models.CharField(max_length=100)
    volume=models.CharField(max_length=100)
    publisher=models.ForeignKey(Publisher,on_delete=models.CASCADE,blank=True,null=True)
    place_of_publication=models.CharField(max_length=100)
    year_of_publication=models.CharField(max_length=100)
    price=models.CharField(max_length=10)
    isbn=models.CharField(max_length=100)
    supplier=models.CharField(max_length=100)
    call_no=models.CharField(max_length=20)
    department=models.ForeignKey(Department,on_delete=models.CASCADE,blank=True,null=True)
    subject=models.ForeignKey(Subject,on_delete=models.CASCADE,blank=True,null=True)
    dept_accession_no=models.CharField(max_length=100)
    short_note=models.TextField(default="বই সম্পর্কে কিছু লেখা নেই")
    remarks=models.TextField(null=True, blank=True)
    cover_image=models.ImageField(upload_to='media/',blank=True,null=True)
    ebook_file=models.FileField(upload_to='media/',blank=True,null=True)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("bookdetails", args=[str(self.id)])
    
class BookIssue(models.Model):
    borrower_name=models.CharField(max_length=150, blank=True, null=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
    )
    book=models.ManyToManyField(Book,)
    issue_date=models.DateField()
    due_date=models.DateField()
    returned_date=models.DateField( null=True, blank=True,)
    returned=models.BooleanField( default=False)
    amount_fine=models.IntegerField( null=True, blank=True,)
    def save(self, *args, **kwargs):
        if self.returned_date is not None:
            diff=(self.returned_date-self.due_date).days
        else:
            diff=0
        if diff>0 and not self.returned:
            self.returned_date= now().date()
            self.amount_fine = diff*2
        if self.user is not None and self.borrower_name is None :
            self.borrower_name=self.user.name
        super(BookIssue, self).save(*args, **kwargs)
    '''def Child_Element_link(self):
        p=StudentProfile.objects.filter(user=self.user).first()
        str=format_html('<a href="%s" target="_blank">%s</a></div><br>----------> ' )  % (reverse("admin:accounts_studentprofile_change", args=([p.id])) , escape(p.roll))
        return str ''' 
    
