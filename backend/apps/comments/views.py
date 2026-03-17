from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from apps.posts.models import Post
from .models import Comment


@login_required
def add_comment(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":

        content = request.POST.get("content")

        Comment.objects.create(
            post=post,
            author=request.user,
            content=content
        )

    return redirect("/posts/feed/")