

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_relationships_orders_links import UserRelationshipsOrdersLinks


class UserRelationshipsOrders(UniversalBaseModel):
    """
    User orders
    """

    links: UserRelationshipsOrdersLinks

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
