

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .regional_store import RegionalStore
from .rescale_region import RescaleRegion


class RegionalStorageResponse(UniversalBaseModel):
    rescale_region: typing_extensions.Annotated[
        typing.Optional[RescaleRegion], FieldMetadata(alias="rescaleRegion"), pydantic.Field(alias="rescaleRegion")
    ] = None
    regional_stores: typing_extensions.Annotated[
        typing.Optional[typing.List[RegionalStore]],
        FieldMetadata(alias="regionalStores"),
        pydantic.Field(alias="regionalStores"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
