

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rescale_region import RescaleRegion


class HtcRegionComputeSettings(UniversalBaseModel):
    compute_region: typing_extensions.Annotated[
        typing.Optional[RescaleRegion], FieldMetadata(alias="computeRegion"), pydantic.Field(alias="computeRegion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
