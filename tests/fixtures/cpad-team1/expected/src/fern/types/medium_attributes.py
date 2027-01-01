

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .medium_attributes_media_type import MediumAttributesMediaType


class MediumAttributes(UniversalBaseModel):
    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    Media's file absolute path/url
    """

    file: typing.Optional[bytes] = pydantic.Field(default=None)
    """
    Medium to be uploaded
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Medium file size in megabytes
    """

    media_type: typing.Optional[MediumAttributesMediaType] = pydantic.Field(default=None)
    """
    medium type
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Medium's creation date
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Medium's last edit date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
