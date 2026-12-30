

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProcessHeating(UniversalBaseModel):
    """
    Heating related parameters
    """

    set_: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="set"),
        pydantic.Field(alias="set", description="Heating set point in Celsius degrees."),
    ] = None
    """
    Heating set point in Celsius degrees.
    """

    act: typing.Optional[float] = pydantic.Field(default=None)
    """
    Actual heating temperature in Celsius degrees.
    """

    running: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Heating ON/OFF status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
