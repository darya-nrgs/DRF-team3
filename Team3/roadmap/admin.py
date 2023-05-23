from django.contrib import admin
from .models import HashtagModels , RoadmapModels , StepsModels , Like ,Comment
# Register your models here.
admin.site.register(HashtagModels)
admin.site.register(StepsModels)
admin.site.register(RoadmapModels)
admin.site.register(Like)
admin.site.register(Comment)