

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .function_parameters import FunctionParameters
from .function_spot_value_valid import FunctionSpotValueValid


class FunctionSpot(FunctionParameters):
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    x: typing.Optional[int] = None
    y: typing.Optional[int] = None
    id: typing.Optional[str] = None
    value_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="valueT"), pydantic.Field(alias="valueT")
    ] = None
    value_valid: typing_extensions.Annotated[
        typing.Optional[FunctionSpotValueValid], FieldMetadata(alias="valueValid"), pydantic.Field(alias="valueValid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
