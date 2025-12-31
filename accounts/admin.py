from django.contrib import admin

# Register your models here.
from .models import CustomUser,TeacherProfile,StudentProfile
from django_admin_listfilter_dropdown.filters import (
    DropdownFilter, ChoiceDropdownFilter, RelatedDropdownFilter
)
# Register your models here.
@admin.register(CustomUser)
class UserAdmin(admin.ModelAdmin):
    list_display=['email', 'name','phone']
    search_fields=['email', 'name','phone']

    


@admin.register(TeacherProfile)
class UserAdmin(admin.ModelAdmin):
    list_display=[ 'name','service_id','designation','department','user']
    search_fields=[ 'name','service_id','designation','department','user']


@admin.register(StudentProfile)
class UserAdmin(admin.ModelAdmin):
    list_display=[ 'name','roll','session','library_card_no','department','user']
    search_fields=[ 'name','roll','session','library_card_no','department','user']
    list_filter = (
        # for ordinary fields
        #('designation', DropdownFilter),
        # for choice fields
        #('a_choicefield', ChoiceDropdownFilter),
        # for related fields
        ('department', RelatedDropdownFilter),
        ('session', DropdownFilter),
    )