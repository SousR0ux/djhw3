from django.db import models

class Tag(models.Model):
    name = models.CharField('раздел', max_length=50, unique=True)
    class Meta:
        ordering = ['name']
        verbose_name = 'Раздел'
        verbose_name_plural = 'Разделы'
    def __str__(self): return self.name

class Article(models.Model):
    title = models.CharField('заголовок', max_length=200)
    text = models.TextField('текст')
    image = models.CharField('картинка', max_length=255, blank=True)
    published_at = models.DateTimeField('дата публикации')
    tags = models.ManyToManyField('Tag', through='Scope', related_name='articles', blank=True)
    class Meta:
        ordering = ['-published_at']
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
    def __str__(self): return self.title

class Scope(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='scopes')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='scopes')
    is_main = models.BooleanField('основной', default=False)
    class Meta:
        ordering = ['-is_main', 'tag__name']
        verbose_name = 'Тематика статьи'
        verbose_name_plural = 'Тематики статьи'
    def __str__(self): return f'{"★ " if self.is_main else ""}{self.article} — {self.tag}'
