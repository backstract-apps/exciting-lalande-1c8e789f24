from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    id: uuid.UUID
    name: str
    email: Optional[str]=None
    age: Optional[float]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    id: uuid.UUID
    name: str
    email: Optional[str]=None
    age: Optional[float]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




# Query Parameter Validation Schemas

class GetUserQueryParams(BaseModel):
    """Query parameter validation for get_user"""
    user_id: Optional[str] = Field(None)

    class Config:
        populate_by_name = True
