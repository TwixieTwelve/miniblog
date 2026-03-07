from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from django.views.generic import TemplateView
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Post
from .serializers import PostSerializer
from apps.friends.models import Friendship

from django.shortcuts import get_object_or_404
from django.views import View
from django.http import JsonResponse

from apps.posts.models import Category



class FeedView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        friends_ids = Friendship.objects.filter(
            user=user
        ).values_list("friend_id", flat=True)

        posts = Post.objects.feed_for_user(request.user)

        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)
    


class FeedPageView(LoginRequiredMixin, TemplateView):
    template_name = "posts/feed.html"

    def get(self, request, *args, **kwargs):
        category_id = request.GET.get("category")

        posts = Post.objects.feed_for_user(request.user)

        if category_id:
            posts = posts.filter(category_id=category_id)

        categories = Category.objects.all()

        return render(request, self.template_name, {
            "posts": posts,
            "categories": categories,
        })
    








class PostDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, post_id):

        post = get_object_or_404(Post, id=post_id)

        post.views_count += 1
        post.save(update_fields=["views_count"])

        serializer = PostSerializer(post)

        return Response(serializer.data)
    

class PostDetailPageView(LoginRequiredMixin, TemplateView):

    template_name = "posts/post_detail.html"

    def get(self, request, post_id):

        post = get_object_or_404(Post, id=post_id)

        post.views_count += 1
        post.save(update_fields=["views_count"])

        return render(request, self.template_name, {"post": post})