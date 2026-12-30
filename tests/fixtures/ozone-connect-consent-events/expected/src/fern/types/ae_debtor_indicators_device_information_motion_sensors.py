

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_device_information_motion_sensors_status import (
    AeDebtorIndicatorsDeviceInformationMotionSensorsStatus,
)


class AeDebtorIndicatorsDeviceInformationMotionSensors(UniversalBaseModel):
    status: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformationMotionSensorsStatus],
        FieldMetadata(alias="Status"),
        pydantic.Field(alias="Status"),
    ] = None
    accelerometer: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Accelerometer"), pydantic.Field(alias="Accelerometer")
    ] = None
    gyroscope: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Gyroscope"), pydantic.Field(alias="Gyroscope")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
