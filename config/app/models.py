from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True,null=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    id = models
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    image = models.ImageField(upload_to="images/",blank=True,null=True)
    description = models.TextField(blank=True,null=True)
    quantity = models.IntegerField(default=0)
    is_published = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"ID: {self.pk}, Name: {self.name}"






