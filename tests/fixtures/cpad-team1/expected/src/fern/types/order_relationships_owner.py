

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_relationships_owner_data import OrderRelationshipsOwnerData
from .order_relationships_owner_links import OrderRelationshipsOwnerLinks


class OrderRelationshipsOwner(UniversalBaseModel):
    """
    Order owner
    """

    links: typing.Optional[OrderRelationshipsOwnerLinks] = None
    data: typing.Optional[OrderRelationshipsOwnerData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
