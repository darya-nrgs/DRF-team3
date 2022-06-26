from django.contrib import admin
from .models import HashtagModels , RoadmapModels , StepsModels , LikeModels ,Comment
# Register your models here.
admin.site.register(HashtagModels)
admin.site.register(StepsModels)
admin.site.register(RoadmapModels)
admin.site.register(LikeModels)
admin.site.register(Comment)