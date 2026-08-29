from django.db import models
from django.conf import settings
# Create your models here.

class VocabularyModel(models.Model):
    word = models.CharField(max_length=50,unique=True,primary_key=True)
    meaning = models.CharField(max_length=100)
    def __str__(self):
        return self.word

class VocabLabel(models.Model):
    word_id = models.ForeignKey(VocabularyModel,on_delete=models.CASCADE,related_name='vocab_labels')
    user_id = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    date = models.DateTimeField()
    review_count = models.IntegerField(default=0)
    def __str__(self):
        return str(self.word_id) + " : " +str( self.user_id )