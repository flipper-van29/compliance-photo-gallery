from pydantic import BaseModel, HttpUrl
from typing import List

class ImagePair(BaseModel):
    compliance_id: str
    original_url: HttpUrl
    edited_url: HttpUrl

class Property(BaseModel):
    address: str
    images: List[ImagePair] = []
