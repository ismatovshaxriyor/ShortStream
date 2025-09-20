import os
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import List

from database.models import Reel

router = APIRouter(prefix="/reels", tags=["reels"])

UPLOAD_DIR = "media/reels/"

def parse_int_list(v: str) -> List[str]:
    return [str(x) for x in v.split(",") if x.strip()]

@router.post("/create_reel")
async def create_reel(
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
        schedulereelCreate: str = Form(None),
        collabrationUsers: str = Form(description="123, 123"),
        file: UploadFile = File(...),
    ):

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    collabrationUsers = parse_int_list(collabrationUsers)

    path = os.path.join(UPLOAD_DIR, file.filename)
    contents = await file.read()
    with open(path, "wb") as f:
        f.write(contents)

    reel = await Reel.create(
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

        schedule_reel_create=schedulereelCreate,
        url=path,
        collabration_users=collabrationUsers,

    )
    return reel


@router.get("/get_reels_by_user_id/user_id={user_id}")
async def get_reels_by_user_id(user_id: int) -> List[dict]:
    try:
        reelses = await Reel.filter(
            collabration_users__contains=user_id
        ).all()
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ma'lumotlar bazasida kutilmagan xato yuz berdi: {e}"
        )

    if not reelses:
        raise HTTPException(
            status_code=404,
            detail="Bu foydalanuvchiga tegishli reellar topilmadi."
        )

    if not reelses:
        return {"message": "Bu foydalanuvchi uchun reellar topilmadi"}

    reel_list = []
    for reel in reelses:
        formatted_reel = {
            "id": reel.id,
            "title": reel.title,
            "music": reel.music,
            "location": reel.location,
            "Audience": reel.audience,
            "likes": {
                "turnOffLikes": str(reel.turn_off_likes).lower(),
                "likes_count": reel.likes_count,
                "likedMe": True,
                "hideLikesCount": str(reel.hide_likes_count).lower(),
            },
            "comments": {
                "turnOffComment": str(reel.turn_off_comment).lower(),
                "comments_count": reel.comments_count,
                "hideCommentsCount": str(reel.hide_comments_count).lower(),
            },
            "share": {
                "turnOffShare": str(reel.turn_off_share).lower(),
                "share_count": reel.share_count,
                "hideSharesCount": str(reel.hide_shares_count).lower(),
            },
            "gifts": {
                "turnOffGifts": str(reel.turn_off_gifts).lower(),
                "giftsCount": reel.gifts_count,
                "hideGiftsCount": str(reel.hide_gifts_count).lower(),
            },
            "collabrationUsers": reel.collabration_users,
            "url": reel.reels 
        }
        reel_list.append(formatted_reel)
        
    return reel_list


@router.delete("/delete_reel/{reel_id}")
async def delete_post_by_user_id(post_id: str):
    try:
        post = await Reel.get_or_none(id=post_id)
        if not post:
            raise HTTPException(
                status_code=404,
                detail="Post topilmadi"
            )
        file = post.url
        os.remove(file)
        await post.delete()
        return {"message": "Post muvaffaqiyatli o'chirildi"}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ma'lumotlar bazasida kutilmagan xato yuz berdi: {e}"
        )


@router.patch("/update_reel/{reel_id}")
async def update_reel(reel_id: str, keys: List[str], values: List[str]):
    try:
        reel = await Reel.get_or_none(id=reel_id)
        if not reel:
            raise HTTPException(
                status_code=404,
                detail="Reel topilmadi"
            )
        if len(keys) != len(values):
            raise HTTPException(
                status_code=400,
                detail="Keys va values soni teng emas"
            )
        for i in range(len(keys)):
            setattr(reel, keys[i], values[i])
        await reel.save()
        return {"message": "Reel muvaffaqiyatli yangilandi"}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ma'lumotlar bazasida kutilmagan xato yuz berdi: {e}"
        )