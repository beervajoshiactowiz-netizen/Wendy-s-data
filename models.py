from pydantic import BaseModel, HttpUrl,field_validator
from typing import Optional,List,Dict
import re
import json

class Outlet(BaseModel):
    Name:str
    MapUrl:str
    street:str
    city:str
    postalCode:Optional[int]=None
    country:str
    Phone:str
    DeliveryOption:Optional[str]
    Services:Optional[str]
    Restimings:Optional[str]
    driveThroughtimings:Optional[str]

    @field_validator("postalCode", mode="before")
    @classmethod
    def parse_postal(cls, v):
        if not v:
            return None
        digits = ''.join(filter(str.isdigit, str(v)))
        return int(digits) if digits else None

    @field_validator("MapUrl", mode="before")
    def url_check(cls, v):
        if not v:
            return None
        if str(v).startswith("http"):
            return str(v)
        return None

    @field_validator("DeliveryOption", "Services", "Restimings", "driveThroughtimings", mode="before")
    @classmethod
    def to_json(cls, v):
        if not v:
            return None
        if isinstance(v, (list, dict)):
            return json.dumps(v)
        return str(v)

