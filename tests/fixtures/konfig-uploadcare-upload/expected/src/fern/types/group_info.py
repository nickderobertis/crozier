

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GroupInfo(UniversalBaseModel):
    """
    File group information object.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Group's unique ID.
    """

    datetime_created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO-8601 date and time when the group was created.
    """

    datetime_stored: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO-8601 date and time when the group was marked as stored.
    """

    files_count: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number of the files in the group.
    """

    cdn_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Group's CDN URL.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Group's API resource URL. See the [REST API](/api-refs/rest-api/) documentation for details.
    """

    files: typing.Optional[typing.List[typing.Any]] = pydantic.Field(default=None)
    """
    The list of files in the group. An array may contain null values if a file has been removed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
