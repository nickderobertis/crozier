

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProcessLift(UniversalBaseModel):
    """
    Evaporating flask lift related parameters.
    """

    set_: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="set"),
        pydantic.Field(
            alias="set",
            description="Set point in millimeters. For I-300pro this needs to be either 0 for the upper or 220 for the lower position.",
        ),
    ] = None
    """
    Set point in millimeters. For I-300pro this needs to be either 0 for the upper or 220 for the lower position.
    """

    act: typing.Optional[float] = pydantic.Field(default=None)
    """
    Actual value in millimeters.
    """

    limit: typing.Optional[float] = pydantic.Field(default=None)
    """
    Absolute maximum value in millimeters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
