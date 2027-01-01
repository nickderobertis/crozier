

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_relationships_category import ProductRelationshipsCategory
from .product_relationships_reviews import ProductRelationshipsReviews
from .product_relationships_supplier import ProductRelationshipsSupplier


class ProductRelationships(UniversalBaseModel):
    """
    Related resources to this product resource
    """

    supplier: ProductRelationshipsSupplier = pydantic.Field()
    """
    Product's supplier
    """

    category: ProductRelationshipsCategory = pydantic.Field()
    """
    Product's Category
    """

    reviews: ProductRelationshipsReviews = pydantic.Field()
    """
    Product's Reviews
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
