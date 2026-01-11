from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=30, verbose_name='Имя')
    subject = models.CharField(max_length=10, verbose_name='Предмет')

    class Meta:
        verbose_name = 'Учитель'
        verbose_name_plural = 'Учителя'

    def __str__(self):
        return f"{self.name} ({self.subject})"


class Student(models.Model):
    name = models.CharField(max_length=30, verbose_name='Имя')
    teachers = models.ManyToManyField(Teacher, related_name='students')
    group = models.CharField(max_length=10, verbose_name='Класс')

    class Meta:
        verbose_name = 'Ученик'
        verbose_name_plural = 'Ученики'
        ordering = ['group']         

    def __str__(self):
        return f"{self.name} ({self.group})"


# class SubjectLearn(models.Model):
#     teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='subject_learns')
#     student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='subject_learns')
    

#     class Meta:
#         verbose_name = 'Изучаемый предмет'
#         verbose_name_plural = 'Изучаемые предметы'    