from django.contrib import admin
from .models import Useraccount

# Register your models here.
@admin.register(Useraccount)
class UseraccountAdmin(admin.ModelAdmin):
    list_display = ('firstname', 'lastname', 'email', 'phonenumber', 'role')
    search_fields = ('firstname', 'lastname', 'email', 'phonenumber')
    list_filter = ('role',)
