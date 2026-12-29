

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DirectoryFileResponse(UniversalBaseModel):
    """
    API response schema for a directory file.
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the directory file.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    project_id: str = pydantic.Field()
    """
    Project the directory file belongs to.
    """

    directory_id: str = pydantic.Field()
    """
    Directory the file belongs to.
    """

    unique_id: str = pydantic.Field()
    """
    Unique identifier for the file in the directory
    """

    display_name: str = pydantic.Field()
    """
    Display name for the file.
    """

    data_source_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional data source credential associated with the file.
    """

    file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    File ID for the storage location.
    """

    deleted_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Soft delete marker when the file is removed upstream or by user action.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
