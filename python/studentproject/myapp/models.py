from django.db import models


class Student(models.Model):
    stdid = models.CharField(max_length=10, verbose_name='รหัสนักศึกษา')
    name = models.CharField(max_length=100, verbose_name='ชื่อ-นามสกุล')
    score = models.IntegerField(verbose_name='คะแนน')

    class Meta:
        db_table = 'student'

    def __str__(self):
        return self.name
