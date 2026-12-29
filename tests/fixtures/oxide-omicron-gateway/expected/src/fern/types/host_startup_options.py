

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HostStartupOptions(UniversalBaseModel):
    boot_net: bool
    boot_ramdisk: bool
    bootrd: bool
    kbm: bool
    kmdb: bool
    kmdb_boot: bool
    phase2recovery_mode: typing_extensions.Annotated[
        bool, FieldMetadata(alias="phase2_recovery_mode"), pydantic.Field(alias="phase2_recovery_mode")
    ]
    prom: bool
    verbose: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
