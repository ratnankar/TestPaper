from django.contrib import admin
from .models import Question
from .models import Candidate
from .models import Result

admin.site.register(Question)
admin.site.register(Candidate)
admin.site.register(Result)