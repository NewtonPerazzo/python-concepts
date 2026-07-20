from models.product import ProductRequest, ProductResponse
import random


class ProductService:
    def __init__(self):
        self.products: list[ProductResponse] = []

    def create_product(
        self,
        product_data: ProductRequest
    ) -> ProductResponse | None:
        product = ProductResponse(
            id=str(random.random()),
            name=product_data.name,
            price=product_data.price
        )

        is_product_exists = len([prod for prod in self.products if prod.id == product.id]) > 0

        if is_product_exists:
            return None
        self.products.append(product)
        return product

    def list_products(
        self
    ) -> list[ProductResponse]:
        return self.products

    def get_product_by_id(
        self,
        product_id: str
    ) -> ProductResponse | None:
        for product in self.products:
            if product.id == product_id:
                return product

        return None

    def delete_product(
            self,
            product_id: str
    ) -> list[ProductResponse] | None:
        new_list = [product for product in self.products if product.id != product_id]
        self.products = new_list
        return new_list


product_service = ProductService()