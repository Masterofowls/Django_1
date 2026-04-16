from django.db import models


# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=128, null=False, blank=False, verbose_name="заголовок", help_text="укажите заголовок")
    text = models.TextField(null=True, blank=True, verbose_name="текст поста")
    image = models.ImageField(upload_to='posts/%Y/%m/%d/', null=True, blank=True, verbose_name='картинки')
    category = models.ForeignKey("Category", null=True, verbose_name="категория", on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'
        ordering = ['title']

    def __str__(self):
        return self.title

class Category(models.Model):
    title = models.CharField(max_length=128, null=False, blank=False)
    description = models.TextField(null=False, blank=False, default ="")

    def __str__(self):
        return self.title
