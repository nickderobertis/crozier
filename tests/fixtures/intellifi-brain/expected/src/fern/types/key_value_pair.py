

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_read_only import IdReadOnly
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class KeyValuePair(UniversalBaseModel):
    id: typing.Optional[IdReadOnly] = None
    kv_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the value.
    """

    kv_value: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    The value of the key value pair.
    """

    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
