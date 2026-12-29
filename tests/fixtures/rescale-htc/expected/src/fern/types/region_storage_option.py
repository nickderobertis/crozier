

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_provider import CloudProvider
from .rescale_region import RescaleRegion


class RegionStorageOption(UniversalBaseModel):
    storage_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storageName"), pydantic.Field(alias="storageName")
    ] = None
    region: typing.Optional[RescaleRegion] = None
    provider: typing.Optional[CloudProvider] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
