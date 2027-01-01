

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .review_relationships_owner_data import ReviewRelationshipsOwnerData
from .review_relationships_owner_links import ReviewRelationshipsOwnerLinks


class ReviewRelationshipsOwner(UniversalBaseModel):
    """
    Review owner
    """

    links: typing.Optional[ReviewRelationshipsOwnerLinks] = None
    data: typing.Optional[ReviewRelationshipsOwnerData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
