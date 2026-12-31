

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_relationships_media import UserRelationshipsMedia
from .user_relationships_orders import UserRelationshipsOrders
from .user_relationships_payments import UserRelationshipsPayments
from .user_relationships_reviews import UserRelationshipsReviews
from .user_relationships_role import UserRelationshipsRole


class UserRelationships(UniversalBaseModel):
    """
    Related resources to this user resource
    """

    role: UserRelationshipsRole = pydantic.Field()
    """
    User role info
    """

    orders: UserRelationshipsOrders = pydantic.Field()
    """
    User orders
    """

    media: UserRelationshipsMedia = pydantic.Field()
    """
    User orders
    """

    reviews: UserRelationshipsReviews = pydantic.Field()
    """
    User Reviews
    """

    payments: UserRelationshipsPayments = pydantic.Field()
    """
    User Reviews
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
