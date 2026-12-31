

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_read_only import IdReadOnly
from .time_created import TimeCreated
from .time_last_accessed import TimeLastAccessed
from .time_updated import TimeUpdated
from .url import Url


class Blob(UniversalBaseModel):
    blob_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique key to the blob
    """

    content_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Media type of the resource. Automatically detected when not given in a POST.
    """

    download_url: typing.Optional[Url] = None
    filename: typing.Optional[str] = pydantic.Field(default=None)
    """
    Filename of the blob
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hash of the blob
    """

    id: typing.Optional[IdReadOnly] = None
    time_created: typing.Optional[TimeCreated] = None
    time_last_accessed: typing.Optional[TimeLastAccessed] = None
    time_updated: typing.Optional[TimeUpdated] = None
    upload_url: typing.Optional[Url] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
