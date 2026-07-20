from pydantic import BaseModel, Field

# BaseModel class has automatical validation, data convertion, serialization, generate schemas and FastAPI integration 
class ProductRequest(BaseModel):
    name: str = Field(
        min_length=3,
        max_length=100
    )
    price: float = Field(gt=0)


class ProductResponse(BaseModel):
    id: str
    name: str = Field(
        min_length=3,
        max_length=100
    )
    price: float = Field(gt=0)