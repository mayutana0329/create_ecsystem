from django.db import models

# Create your models here.

class account_user(models.Model):
    class Meta:
        db_table = 'account_user'
    user_id = models.CharField(max_length=128,primary_key=True)
    password = models.CharField(max_length=256)
    name = models.CharField(max_length=128)
    address = models.CharField(max_length=256)

class shopping_category(models.Model):
    class Meta:
        db_table = 'shopping_category'
    category_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=256)

class shopping_item(models.Model):
    class Meta:
        db_table = 'shopping_item'
    item_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=128)
    manufacturer = models.CharField(max_length=32)
    color = models.CharField(max_length=16)
    price = models.IntegerField()
    stock = models.IntegerField()
    recommended = models.BooleanField(default=False)
    category_id = models.ForeignKey(shopping_category, on_delete=models.CASCADE)

class shopping_itemsincart(models.Model):
    class Meta:
        db_table = 'shopping_itemsincart'
    id = models.IntegerField(primary_key=True)
    amount = models.IntegerField()
    booked_date = models.DateTimeField(auto_now_add=True)
    item_id = models.ForeignKey(shopping_item, on_delete=models.CASCADE)
    user_id = models.ForeignKey(account_user, on_delete=models.CASCADE)

class shopping_purchase(models.Model):
    class Meta:
        db_table = 'shopping_purchase'
    purchase_id = models.IntegerField(primary_key=True)
    destination = models.CharField(max_length=256)
    booked_date = models.DateTimeField(auto_now_add=True)
    cancel = models.BooleanField(default=False)
    user_id = models.ForeignKey(account_user, on_delete=models.CASCADE)

class shopping_purchasedetail(models.Model):
    class Meta:
        db_table = 'shopping_purchasedetail'
    purchase_detail_id = models.IntegerField(primary_key=True)
    amount = models.IntegerField()
    item_id = models.ForeignKey(shopping_item, on_delete=models.CASCADE)
    user_id = models.ForeignKey(shopping_purchase, on_delete=models.CASCADE)

class administrator_admin(models.Model):
    class Meta:
        db_table = 'administrator_admin'
    admin_id = models.CharField(max_length=128,primary_key=True)
    password = models.CharField(max_length=256)