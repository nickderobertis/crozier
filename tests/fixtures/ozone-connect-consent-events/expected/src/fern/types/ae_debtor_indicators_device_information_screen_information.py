

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_device_information_screen_information_orientation import (
    AeDebtorIndicatorsDeviceInformationScreenInformationOrientation,
)


class AeDebtorIndicatorsDeviceInformationScreenInformation(UniversalBaseModel):
    pixel_density: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="PixelDensity"),
        pydantic.Field(alias="PixelDensity", description="Screen pixel density"),
    ] = None
    """
    Screen pixel density
    """

    orientation: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationScreenInformationOrientation],
        FieldMetadata(alias="Orientation"),
        pydantic.Field(alias="Orientation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
