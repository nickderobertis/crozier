

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htc_region_compute_settings import HtcRegionComputeSettings
from .htc_region_storage_settings import HtcRegionStorageSettings


class HtcRegionSettings(UniversalBaseModel):
    compute_settings: typing_extensions.Annotated[
        HtcRegionComputeSettings, FieldMetadata(alias="computeSettings"), pydantic.Field(alias="computeSettings")
    ]
    storage_settings: typing_extensions.Annotated[
        HtcRegionStorageSettings, FieldMetadata(alias="storageSettings"), pydantic.Field(alias="storageSettings")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
