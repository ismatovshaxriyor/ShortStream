import os
from turtle import pos
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import List

from database.models import Post

router = APIRouter(prefix="/posts", tags=["Posts"])

UPLOAD_DIR = "media/posts/"

def parse_int_list(v: str) -> List[str]:
    return [str(x) for x in v.split(",") if x.strip()]

@router.post("/create_post")
async def create_post(
        title: str = Form(...),
        music: str = Form(None),
        location: str = Form(None),
        audience: str = Form(None),
        turnOffComment: bool = Form(False),
        turnOffLikes: bool = Form(False),
        turnOffShare: bool = Form(False),
        turnOffGifts: bool = Form(False),
        hideLikesCount: bool = Form(False),
        hideCommentsCount: bool = Form(False),
        hideSharesCount: bool = Form(False),
        hideGiftsCount: bool = Form(False),
        schedulePostCreate: str = Form(None),
        collabrationUsers: str = Form(description="123, 123"),
        posts: List[UploadFile] = File([])   # rasm/video fayllar
    ):

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    collabrationUsers = parse_int_list(collabrationUsers)

    file_paths = []
    for file in posts:
        path = os.path.join(UPLOAD_DIR, file.filename)
        contents = await file.read()
        with open(path, "wb") as f:
            f.write(contents)
        file_paths.append(path)

    post = await Post.create(
        title=title,
        music=music,
        location=location,
        audience=audience or "Everyone",

        turn_off_comment=turnOffComment,
        turn_off_likes=turnOffLikes,
        turn_off_share=turnOffShare,
        turn_off_gifts=turnOffGifts,

        hide_likes_count=hideLikesCount,
        hide_comments_count=hideCommentsCount,
        hide_shares_count=hideSharesCount,
        hide_gifts_count=hideGiftsCount,

        schedule_post_create=schedulePostCreate,
        posts=file_paths,
        collabration_users=collabrationUsers,

    )
    return post


@router.get("/get_posts_by_user_id/user_id={user_id}")
async def get_posts_by_user_id(user_id: int) -> List[dict]:
    try:
        posts = await Post.filter(
            collabration_users__contains=user_id
        ).all()
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ma'lumotlar bazasida kutilmagan xato yuz berdi: {e}"
        )

    if not posts:
        raise HTTPException(
            status_code=404,
            detail="Bu foydalanuvchiga tegishli postlar topilmadi."
        )

    if not posts:
        return {"message": "Bu foydalanuvchi uchun postlar topilmadi"}

    post_list = []
    for post in posts:
        formatted_post = {
            "id": post.id,
            "title": post.title,
            "music": post.music,
            "location": post.location,
            "Audience": post.audience,
            "likes": {
                "turnOffLikes": str(post.turn_off_likes).lower(),
                "likes_count": post.likes_count,
                "likedMe": True,
                "hideLikesCount": str(post.hide_likes_count).lower(),
            },
            "comments": {
                "turnOffComment": str(post.turn_off_comment).lower(),
                "comments_count": post.comments_count,
                "hideCommentsCount": str(post.hide_comments_count).lower(),
            },
            "share": {
                "turnOffShare": str(post.turn_off_share).lower(),
                "share_count": post.share_count,
                "hideSharesCount": str(post.hide_shares_count).lower(),
            },
            "gifts": {
                "turnOffGifts": str(post.turn_off_gifts).lower(),
                "giftsCount": post.gifts_count,
                "hideGiftsCount": str(post.hide_gifts_count).lower(),
            },
            "collabrationUsers": post.collabration_users,
            "url": post.posts 
        }
        post_list.append(formatted_post)
        
    return post_list


@router.delete("/delete_post/{post_id}")
async def delete_post_by_user_id(post_id: str):
    try:
        post = await Post.get_or_none(id=post_id)
        if not post:
            raise HTTPException(
                status_code=404,
                detail="Post topilmadi"
            )
        file = post.posts
        for f in file:
            os.remove(f)
        await post.delete()
        return {"message": "Post muvaffaqiyatli o'chirildi"}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ma'lumotlar bazasida kutilmagan xato yuz berdi: {e}"
        )


@router.patch("/update_post/{post_id}")
async def update_reel(post_id: str, keys: List[str], values: List[str]):
    try:
        post = await Post.get_or_none(id=post_id)
        if not post:
            raise HTTPException(
                status_code=404,
                detail="Post topilmadi"
            )
        if len(keys) != len(values):
            raise HTTPException(
                status_code=400,
                detail="Keys va values soni teng emas"
            )
        for i in range(len(keys)):
            setattr(post, keys[i], values[i])
        await post.save()
        return {"message": "Post muvaffaqiyatli yangilandi"}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ma'lumotlar bazasida kutilmagan xato yuz berdi: {e}"
        )