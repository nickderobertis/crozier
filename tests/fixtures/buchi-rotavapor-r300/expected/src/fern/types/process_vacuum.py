

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProcessVacuum(UniversalBaseModel):
    """
    Vacuum related parameters.
    """

    set_: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="set"),
        pydantic.Field(alias="set", description="Pressure set point in millibars."),
    ] = None
    """
    Pressure set point in millibars.
    """

    act: typing.Optional[float] = pydantic.Field(default=None)
    """
    Actual pressure value in millibars.
    """

    aerate_valve_open: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="aerateValveOpen"),
        pydantic.Field(alias="aerateValveOpen", description="Aerate valve open/closed flag."),
    ] = None
    """
    Aerate valve open/closed flag.
    """

    aerate_valve_pulse: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="aerateValvePulse"),
        pydantic.Field(
            alias="aerateValvePulse",
            description="Pulses the valve for a short airation equal to a short airate button press on the I-300pro. Since the valve will be closed automatically again after a very short time this will always read false.",
        ),
    ] = None
    """
    Pulses the valve for a short airation equal to a short airate button press on the I-300pro. Since the valve will be closed automatically again after a very short time this will always read false.
    """

    vacuum_valve_open: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="vacuumValveOpen"),
        pydantic.Field(
            alias="vacuumValveOpen",
            description="Vacuum valve open/closed flag. (e.g. for house vacuum, not used in conjunction with BUCHI pumps)",
        ),
    ] = None
    """
    Vacuum valve open/closed flag. (e.g. for house vacuum, not used in conjunction with BUCHI pumps)
    """

    vapor_temp: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vaporTemp"),
        pydantic.Field(alias="vaporTemp", description="Actual vapor temperature in Celsius"),
    ] = None
    """
    Actual vapor temperature in Celsius
    """

    auto_dest_in: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="autoDestIn"),
        pydantic.Field(alias="autoDestIn", description="Actual cooling water In temperature in Celsius"),
    ] = None
    """
    Actual cooling water In temperature in Celsius
    """

    auto_dest_out: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="autoDestOut"),
        pydantic.Field(alias="autoDestOut", description="Actual cooling water Out temperature in Celsius"),
    ] = None
    """
    Actual cooling water Out temperature in Celsius
    """

    power_percent_act: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="powerPercentAct"),
        pydantic.Field(alias="powerPercentAct", description="Actual pump power in percent."),
    ] = None
    """
    Actual pump power in percent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
