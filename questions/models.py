from django.db import models

class Question(models.Model):
    LEVELS = [('easy','Facile'),('hard','Difficile'),('extreme','Estremo')]
    question = models.CharField(max_length=500)
    answer = models.CharField(max_length=200)
    wrong1 = models.CharField(max_length=200)
    wrong2 = models.CharField(max_length=200)
    wrong3 = models.CharField(max_length=200)
    level = models.CharField(max_length=10, choices=LEVELS)

    def to_dict(self):
        import random
        choices = [ self.wrong1, self.wrong2, self.wrong3]
        random.shuffle(choices)
        return {
            "text": self.question,        # testo della domanda
            "choices": choices,           # scelte mescolate
            "answer_index": choices.index(self.answer)  # solo indice corretto
        }

class Result(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    score = models.IntegerField()
    total = models.IntegerField()
    level = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
