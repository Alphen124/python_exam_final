from django.db import models


class Product(models.Model):
    pro_id = models.CharField(max_length=20, unique=True, verbose_name='รหัสสินค้า')
    pro_name = models.CharField(max_length=100, verbose_name='ชื่อสินค้า')
    pro_type = models.CharField(
        max_length=10,
        choices=[('CPU', 'CPU'), ('RAM', 'RAM')],
        verbose_name='ประเภทสินค้า',
    )
    pro_price = models.FloatField(verbose_name='ราคาสินค้า')
    pro_quantity = models.IntegerField(verbose_name='จำนวนสินค้าที่รับเข้า')
    pro_date = models.DateField(verbose_name='วันที่รับสินค้าเข้า')

    class Meta:
        db_table = 'product'

    def __str__(self):
        return f'{self.pro_id} - {self.pro_name}'

