from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet
from .models import Article, Tag, Scope

class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        super().clean()
        cnt = 0
        for form in self.forms:
            if not hasattr(form, 'cleaned_data'): 
                continue
            if form.cleaned_data.get('DELETE'):
                continue
            if form.cleaned_data.get('is_main'):
                cnt += 1
        if cnt == 0:
            raise ValidationError('Нужно выбрать один основной раздел.')
        if cnt > 1:
            raise ValidationError('Основной раздел должен быть ровно один.')

class ScopeInline(admin.TabularInline):
    model = Scope
    extra = 1
    formset = ScopeInlineFormset

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
    date_hierarchy = 'published_at'
    inlines = [ScopeInline]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
