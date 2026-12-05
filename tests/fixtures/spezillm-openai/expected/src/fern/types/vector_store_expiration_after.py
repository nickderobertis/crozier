

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vector_store_expiration_after_anchor import VectorStoreExpirationAfterAnchor


class VectorStoreExpirationAfter(UniversalBaseModel):
    """
    The expiration policy for a vector store.
    """

    anchor: VectorStoreExpirationAfterAnchor = pydantic.Field()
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
