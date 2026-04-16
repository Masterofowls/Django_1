import csv
from django.core.management.base import BaseCommand
from posts.models import Post, Category

class Command(BaseCommand):
  help = 'импорт'
  def add_arguments(self, parser):
    parser.add_argument('filename', type = str, help = 'путь до файла')
  def handle(self, *args, **options):
    filename = options['filename']
    file = open(filename, "r", encoding = "utf-8")
    reader = list(csv.reader(file))
    print(list(reader))
    for post in reader[1:]:
      print(post)
      post_name, category_name = post
      category = Category.objects.get_or_create(title = category_name)
