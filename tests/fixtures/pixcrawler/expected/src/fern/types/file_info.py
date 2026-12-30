

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backend_schemas_storage_storage_tier import BackendSchemasStorageStorageTier


class FileInfo(UniversalBaseModel):
    """
    Model for individual file information.
    """

    file_id: str = pydantic.Field()
    """
    File ID
    """

    filename: str = pydantic.Field()
    """
    File name
    """

    size_bytes: int = pydantic.Field()
    """
    File size in bytes
    """

    storage_tier: BackendSchemasStorageStorageTier = pydantic.Field()
    """
    Storage tier
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    last_accessed: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last access timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
