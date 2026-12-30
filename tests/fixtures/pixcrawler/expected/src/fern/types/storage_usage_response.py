

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StorageUsageResponse(UniversalBaseModel):
    """
    Response model for storage usage statistics.
    """

    total_size_bytes: int = pydantic.Field()
    """
    Total storage used in bytes
    """

    total_size_gb: float = pydantic.Field()
    """
    Total storage used in GB
    """

    file_count: int = pydantic.Field()
    """
    Total number of files
    """

    hot_storage_bytes: int = pydantic.Field()
    """
    Hot tier storage in bytes
    """

    warm_storage_bytes: int = pydantic.Field()
    """
    Warm tier storage in bytes
    """

    cold_storage_bytes: int = pydantic.Field()
    """
    Cold tier storage in bytes
    """

    last_updated: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
