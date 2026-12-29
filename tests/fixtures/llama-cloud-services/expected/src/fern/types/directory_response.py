

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DirectoryResponse(UniversalBaseModel):
    """
    API response schema for a directory.
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the directory.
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
    Project the directory belongs to.
    """

    name: str = pydantic.Field()
    """
    Human-readable name for the directory.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional description shown to users.
    """

    data_source_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional data source id the directory syncs from. Null if just manual uploads.
    """

    deleted_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Optional timestamp of when the directory was deleted. Null if not deleted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
