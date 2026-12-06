

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_vector_store_request_expires_after_anchor import UpdateVectorStoreRequestExpiresAfterAnchor


class UpdateVectorStoreRequestExpiresAfter(UniversalBaseModel):
    """
    The expiration policy for a vector store.
    """

    anchor: UpdateVectorStoreRequestExpiresAfterAnchor = pydantic.Field()
    """
    Anchor timestamp after which the expiration policy applies. Supported anchors: `last_active_at`.
    """

    days: int = pydantic.Field()
    """
    The number of days after the anchor time that the vector store will expire.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
