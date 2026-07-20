from fastapi import APIRouter, HTTPException, status

from models.product import ProductRequest, ProductResponse
from services.service import product_service


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    product_data: ProductRequest
) -> ProductResponse:
    product = product_service.create_product(
        product_data
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product ID already exists"
        )

    return product


@router.get(
    "",
    response_model=list[ProductResponse]
)
def list_products() -> list[ProductResponse]:
    return product_service.list_products()


@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def get_product(
    product_id: str
) -> ProductResponse:
    product = product_service.get_product_by_id(
        product_id
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    # FastAPI makes a serialization and return JSON instead of class ProductModel
    return product

@router.delete("/{product_id}",
    response_model=list[ProductResponse]
)
def delete_product(
    product_id: str
):  
    existing_product = product_service.get_product_by_id(
        product_id
    )

    if existing_product is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product ID doesn't exists"
        )

    return product_service.delete_product(product_id)