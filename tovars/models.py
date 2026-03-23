from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=100, default='Категория товара')

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=100, default='Название товара')
    description = models.TextField(default='Описание товара')
    photo = models.ImageField(upload_to='laptops', null=True)

    tags = models.ManyToManyField(Tag)

    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        tags = ', '.join(i.name for i in self.tags.all())
        return f'{self.title}: {tags}'


class SerialNumber(models.Model):
    serial_number = models.OneToOneField('Product', on_delete=models.CASCADE)
    number = models.PositiveIntegerField()
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.serial_number} - {self.number}'


class ReviewProduct(models.Model):
    choice_product = models.ForeignKey('Product', on_delete=models.CASCADE)
    comment = models.TextField(default='Комментарий к товару')
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.choice_product} - {self.comment}'
