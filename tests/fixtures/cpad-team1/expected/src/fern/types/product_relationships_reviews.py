

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_relationships_reviews_links import ProductRelationshipsReviewsLinks


class ProductRelationshipsReviews(UniversalBaseModel):
    """
    Product's Reviews
    """

    links: typing.Optional[ProductRelationshipsReviewsLinks] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
