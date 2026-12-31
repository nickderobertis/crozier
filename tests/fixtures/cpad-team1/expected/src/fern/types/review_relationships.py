

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .review_relationships_owner import ReviewRelationshipsOwner
from .review_relationships_product import ReviewRelationshipsProduct


class ReviewRelationships(UniversalBaseModel):
    """
    Related resources to this review
    """

    owner: ReviewRelationshipsOwner = pydantic.Field()
    """
    Review owner
    """

    product: typing.Optional[ReviewRelationshipsProduct] = pydantic.Field(default=None)
    """
    Product that reviewed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
