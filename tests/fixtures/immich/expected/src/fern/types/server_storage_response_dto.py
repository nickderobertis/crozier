

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServerStorageResponseDto(UniversalBaseModel):
    disk_available: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="diskAvailable"),
        pydantic.Field(alias="diskAvailable", description="Available disk space (human-readable format)"),
    ]
    """
    Available disk space (human-readable format)
    """

    disk_available_raw: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="diskAvailableRaw"),
        pydantic.Field(alias="diskAvailableRaw", description="Available disk space in bytes"),
    ]
    """
    Available disk space in bytes
    """

    disk_size: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="diskSize"),
        pydantic.Field(alias="diskSize", description="Total disk size (human-readable format)"),
    ]
    """
    Total disk size (human-readable format)
    """

    disk_size_raw: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="diskSizeRaw"),
        pydantic.Field(alias="diskSizeRaw", description="Total disk size in bytes"),
    ]
    """
    Total disk size in bytes
    """

    disk_usage_percentage: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="diskUsagePercentage"),
        pydantic.Field(alias="diskUsagePercentage", description="Disk usage percentage (0-100)"),
    ]
    """
    Disk usage percentage (0-100)
    """

    disk_use: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="diskUse"),
        pydantic.Field(alias="diskUse", description="Used disk space (human-readable format)"),
    ]
    """
    Used disk space (human-readable format)
    """

    disk_use_raw: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="diskUseRaw"),
        pydantic.Field(alias="diskUseRaw", description="Used disk space in bytes"),
    ]
    """
    Used disk space in bytes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
