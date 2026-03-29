from typing import List
from pydantic import BaseModel


class TranslationRequest(BaseModel):
    texts: List[str]
