from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_user(request: Request, db: Session, user_id: str):
    header_user_id: str = request.headers.get("header-user-id")

    user = aliased(models.Users)
    query = db.query(models.Users, user)

    query = query.join(user, and_(models.Users.id == user_id))

    _ = query.first()

    if _:
        s1, s2 = _
        _ = {
            "__1": s1.to_dict() if hasattr(s1, "to_dict") else vars(s1),
            "__2": s2.to_dict() if hasattr(s2, "to_dict") else vars(s2),
        }

    res = {
        "status": 200,
        "message": "The user_id request has been successfully processed",
        "data": {},
    }
    return res
