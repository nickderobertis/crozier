

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeDebtorIndicatorsDeviceInformationBatteryStatus(UniversalBaseModel):
    level: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Level"), pydantic.Field(alias="Level")
    ] = None
    is_charging: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsCharging"), pydantic.Field(alias="IsCharging")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
