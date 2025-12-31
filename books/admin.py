from django.contrib import admin
from .models import Book,BookIssue,Author,Department,Category,Publisher,NavItem,Subject,Tag,NavElement
from import_export.admin import ExportActionMixin,ImportExportMixin
from import_export.widgets import ManyToManyWidget
from import_export.resources import ModelResource
from django.forms import Field
from import_export import fields, resources
from datetime import datetime
from rangefilter.filters import (
    DateRangeFilterBuilder,
    DateTimeRangeFilterBuilder,
    NumericRangeFilterBuilder,
    DateRangeQuickSelectListFilterBuilder,
)
from django_admin_listfilter_dropdown.filters import (
    DropdownFilter, ChoiceDropdownFilter, RelatedDropdownFilter
)
# Register your models here.

class BookResource(ModelResource):
    
    book =fields.Field(column_name='Book',
        attribute='book',
        widget=ManyToManyWidget(Book, field='title',
                                        separator='|')
    )
    class Meta:
        model = BookIssue
        


@admin.register(Book)
class UserAdmin(admin.ModelAdmin):
    search_fields=[ 'title','subtitle','author','department','subject','publisher','edition']
    autocomplete_fields = ['author','publisher','subject']
    filter_horizontal = ('category','tag',)
    list_display=[ 'title','author','publisher','edition','volume']
    list_filter = (
        # for ordinary fields
        ('publisher', RelatedDropdownFilter),
        # for choice fields
        ('author', RelatedDropdownFilter),
        # for related fields
        ('department', RelatedDropdownFilter),
    )
    '''list_filter = (('publisher', RelatedDropdownFilter),
                   ( 'author',RelatedDropdownFilter))'''
    


@admin.register(BookIssue)
class UserAdmin(ExportActionMixin,admin.ModelAdmin):
    autocomplete_fields = ['user',]
    filter_horizontal = ('book',)
    list_display=['borrower_name','user','book_name','issue_date','due_date','returned_date','amount_fine','returned']
    search_fields=['borrower_name','user','issue_date','due_date','returned_date','amount_fine']
    list_filter = (
        ("issue_date", DateRangeFilterBuilder()),
        ("returned_date", DateRangeQuickSelectListFilterBuilder()),  # Range + QuickSelect Filter
        ("amount_fine",NumericRangeFilterBuilder()),
    )
    save_as = True
    resource_class = BookResource
    
    '''list_filter = (('returned_date', DateRangeFilter),
                   ( 'issue_date',DateRangeFilter))'''
    
    def book_name(self, obj):
        return "\n  ".join([p.title for p in obj.book.all()])
@admin.register(Author)
class UserAdmin(admin.ModelAdmin):
    list_display=[  'name','surname','pen_name','country']
    search_fields=[  'name','surname','pen_name','country']


@admin.register(Department)
class UserAdmin(admin.ModelAdmin):
    list_display=[  'name','code',]
    list_filter=[  'name','code',]

@admin.register(Publisher)
class UserAdmin(admin.ModelAdmin):
    list_display=[  'name','address',]
    search_fields=[  'name','address',]

@admin.register(Category)
class UserAdmin(admin.ModelAdmin):
    list_display=[  'name',]
    filter_fields=[  'name',]


@admin.register(Tag)
class UserAdmin(admin.ModelAdmin):
    list_display=[  'name',]
    filter_fields=[  'name',]

@admin.register(NavItem)
class UserAdmin(admin.ModelAdmin):
    filter_horizontal = ['navelement',]
    list_display=[  'serial','name',]
    search_fields=[  'name',]

@admin.register(NavElement)
class UserAdmin(admin.ModelAdmin):
    filter_horizontal = ['subject',]
    list_display=[  'serial','head',]
    search_fields=[  'head',]
      
@admin.register(Subject)
class UserAdmin(admin.ModelAdmin):
    list_display=[  'name',]
    search_fields=[  'name',]