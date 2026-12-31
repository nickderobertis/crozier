

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RelatedIds(UniversalBaseModel):
    """
    Identifiers related to a specific resource.
    """

    order_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Order ID related to the resource.
    """

    authorization_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Authorization ID related to the resource.
    """

    capture_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Capture ID related to the resource.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
