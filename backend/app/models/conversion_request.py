from pydantic import BaseModel

class ConversionRequest(BaseModel):
    source_format: str
    target_format: str
    filename: str