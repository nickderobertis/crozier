

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Tenant(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    User-defined system ID for the tenant.
    """

    destinations_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of destinations associated with the tenant.
    """

    topics: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of subscribed topics across all destinations for this tenant.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Arbitrary key-value pairs for storing contextual information about the tenant.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO Date when the tenant was created.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO Date when the tenant was last updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
