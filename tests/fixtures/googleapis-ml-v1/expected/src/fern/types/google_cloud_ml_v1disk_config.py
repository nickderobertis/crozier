

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1DiskConfig(UniversalBaseModel):
    """
    Represents the config of disk options.
    """

    boot_disk_size_gb: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="bootDiskSizeGb"),
        pydantic.Field(alias="bootDiskSizeGb", description="Size in GB of the boot disk (default is 100GB)."),
    ] = None
    """
    Size in GB of the boot disk (default is 100GB).
    """

    boot_disk_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bootDiskType"),
        pydantic.Field(
            alias="bootDiskType",
            description='Type of the boot disk (default is "pd-ssd"). Valid values: "pd-ssd" (Persistent Disk Solid State Drive) or "pd-standard" (Persistent Disk Hard Disk Drive).',
        ),
    ] = None
    """
    Type of the boot disk (default is "pd-ssd"). Valid values: "pd-ssd" (Persistent Disk Solid State Drive) or "pd-standard" (Persistent Disk Hard Disk Drive).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
