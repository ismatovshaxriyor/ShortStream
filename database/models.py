from tortoise import fields
from tortoise.models import Model
import uuid


class Post(Model):
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    title = fields.CharField(max_length=255)
    music = fields.CharField(max_length=255, null=True)
    location = fields.CharField(max_length=255, null=True)
    audience = fields.CharField(max_length=50, default="Everyone")

    # options
    turn_off_comment = fields.BooleanField(default=False)
    turn_off_likes = fields.BooleanField(default=False)
    turn_off_share = fields.BooleanField(default=False)
    turn_off_gifts = fields.BooleanField(default=False)

    hide_likes_count = fields.BooleanField(default=False)
    hide_comments_count = fields.BooleanField(default=False)
    hide_shares_count = fields.BooleanField(default=False)
    hide_gifts_count = fields.BooleanField(default=False)

    schedule_post_create = fields.DatetimeField(null=True)

    # counts
    likes_count = fields.IntField(default=0)
    comments_count = fields.IntField(default=0)
    share_count = fields.IntField(default=0)
    gifts_count = fields.IntField(default=0)

    # media
    posts = fields.JSONField(null=True)  # [mediaURL, mediaURL]

    # faqat user_id lar keladi
    collabration_users = fields.JSONField(null=True)  # [userId, userId]

    created_at = fields.DatetimeField(auto_now_add=True)


class Reel(Model):
    id = fields.UUIDField(pk=True, default=uuid.uuid4)
    title = fields.CharField(max_length=255)
    music = fields.CharField(max_length=255, null=True)
    location = fields.CharField(max_length=255, null=True)
    audience = fields.CharField(max_length=50, default="Everyone")

    # options
    turn_off_comment = fields.BooleanField(default=False)
    turn_off_likes = fields.BooleanField(default=False)
    turn_off_share = fields.BooleanField(default=False)
    turn_off_gifts = fields.BooleanField(default=False)

    hide_likes_count = fields.BooleanField(default=False)
    hide_comments_count = fields.BooleanField(default=False)
    hide_shares_count = fields.BooleanField(default=False)
    hide_gifts_count = fields.BooleanField(default=False)

    schedule_post_create = fields.DatetimeField(null=True)

    # counts
    likes_count = fields.IntField(default=0)
    comments_count = fields.IntField(default=0)
    share_count = fields.IntField(default=0)
    gifts_count = fields.IntField(default=0)

    # media
    url = fields.CharField(max_length=500, null=True)

    # faqat user_id lar keladi
    collabration_users = fields.JSONField(null=True)  # [userId, userId]

    created_at = fields.DatetimeField(auto_now_add=True)
