

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatchedMasterApiKey(UniversalBaseModel):
    id: typing.Optional[str] = None
    prefix: typing.Optional[str] = None
    created: typing.Optional[dt.datetime] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A free-form name for the API key. Need not be unique. 50 characters max.
    """

    revoked: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If the API key is revoked, clients cannot use it anymore. (This cannot be undone.)
    """

    expiry_date: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Once API key expires, clients cannot use it anymore.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Since we don't store the api key itself(i.e: we only store the hash) this key will be none for every endpoint apart from create
    """

    is_admin: typing.Optional[bool] = None
    has_expired: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
