

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VehicleElectricMotor(UniversalBaseModel):
    """
    Motor configuration - demonstrates a list inside a choice (single)
    """

    motor_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="motor-name"),
        pydantic.Field(
            alias="motor-name", description="The name of the motor. Examples are 'main-motor' or 'front' etc."
        ),
    ]
    """
    The name of the motor. Examples are 'main-motor' or 'front' etc.
    """

    motor_power: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="motor-power"),
        pydantic.Field(alias="motor-power", description="motor power"),
    ] = None
    """
    motor power
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
