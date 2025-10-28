from django.db import models

# Create your models here.
class SiteSetting(models.Model):
    name_site = models.CharField(max_length=100, verbose_name='Название сайта')
    description_site  = models.TextField(verbose_name='описание сайта')
    logo_site  = models.ImageField(upload_to='logos/', verbose_name='лагатип сайта')
    number_site = models.CharField(max_length=15, verbose_name='номер телефона')
    email_site = models.EmailField(verbose_name='электронная почта')
    locate = models.CharField(max_length=255, verbose_name='местоположение')

    def __str__(self):
        return self.name_site
    
    class Meta:
        verbose_name = "настройка сайта"
        verbose_name_plural = "настройки сайта"