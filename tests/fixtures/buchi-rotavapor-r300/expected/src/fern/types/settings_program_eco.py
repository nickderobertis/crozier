

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsProgramEco(UniversalBaseModel):
    """
    ECO mode settings.
    """

    is_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEnabled"),
        pydantic.Field(alias="isEnabled", description="ECO mode enabled flag."),
    ] = None
    """
    ECO mode enabled flag.
    """

    activation_after_mins: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="activationAfterMins"),
        pydantic.Field(alias="activationAfterMins", description="Activation delay in minutes."),
    ] = None
    """
    Activation delay in minutes.
    """

    heating_bath_temperature: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="heatingBathTemperature"),
        pydantic.Field(
            alias="heatingBathTemperature", description="Heating bath temperature reduction in Celsius degrees."
        ),
    ] = None
    """
    Heating bath temperature reduction in Celsius degrees.
    """

    coolant_temperature: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="coolantTemperature"),
        pydantic.Field(alias="coolantTemperature", description="Coolant temperature increase in Celsius degrees."),
    ] = None
    """
    Coolant temperature increase in Celsius degrees.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
