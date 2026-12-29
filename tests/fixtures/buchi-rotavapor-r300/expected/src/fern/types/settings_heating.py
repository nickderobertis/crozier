

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsHeating(UniversalBaseModel):
    """
    Heating related settings.
    """

    max_temperature: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxTemperature"),
        pydantic.Field(alias="maxTemperature", description="Maximum temperature limitation in Celsius degrees."),
    ] = None
    """
    Maximum temperature limitation in Celsius degrees.
    """

    stop_heating_on_finish: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="stopHeatingOnFinish"),
        pydantic.Field(
            alias="stopHeatingOnFinish",
            description="Heating of heating bath stops after automatic or manual termination of distillation.",
        ),
    ] = None
    """
    Heating of heating bath stops after automatic or manual termination of distillation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
