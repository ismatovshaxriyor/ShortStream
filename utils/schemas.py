from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class PostCreate(BaseModel):
    title: str
    music: Optional[str] = None
    location: Optional[str] = None
    audience: str = "Everyone"

    turnOffComment: bool = False
    turnOffLikes: bool = False
    turnOffShare: bool = False
    turnOffGifts: bool = False

    hideLikesCount: bool = False
    hideCommentsCount: bool = False
    hideSharesCount: bool = False
    hideGiftsCount: bool = False

    schedulePostCreate: Optional[datetime] = None
    collabrationUsers: Optional[List[int]] = []  # user_id lar


class ReelCreate(BaseModel):
    title: str
    music: Optional[str] = None
    location: Optional[str] = None
    audience: str = "Everyone"

    turnOffComment: bool = False
    turnOffLikes: bool = False
    turnOffShare: bool = False
    turnOffGifts: bool = False

    hideLikesCount: bool = False
    hideCommentsCount: bool = False
    hideSharesCount: bool = False
    hideGiftsCount: bool = False

    schedulePostCreate: Optional[datetime] = None
    collabrationUsers: Optional[List[int]] = [] 
