

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .review_relationships_product_data import ReviewRelationshipsProductData
from .review_relationships_product_links import ReviewRelationshipsProductLinks


class ReviewRelationshipsProduct(UniversalBaseModel):
    """
    Product that reviewed
    """

    links: typing.Optional[ReviewRelationshipsProductLinks] = None
    data: typing.Optional[ReviewRelationshipsProductData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
