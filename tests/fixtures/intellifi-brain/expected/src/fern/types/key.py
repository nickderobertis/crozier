

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_read_only import IdReadOnly
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class Key(UniversalBaseModel):
    id: typing.Optional[IdReadOnly] = None
    is_read_only: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not this key can only read and not write.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom label for this API key.
    """

    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    The secret token for authentication.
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
