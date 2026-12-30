

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .function_ref_temp_value_valid import FunctionRefTempValueValid


class FunctionRefTemp(UniversalBaseModel):
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    id: typing.Optional[str] = None
    ref_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="refT"), pydantic.Field(alias="refT")
    ] = None
    value_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="valueT"), pydantic.Field(alias="valueT")
    ] = None
    value_valid: typing_extensions.Annotated[
        typing.Optional[FunctionRefTempValueValid],
        FieldMetadata(alias="valueValid"),
        pydantic.Field(alias="valueValid"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
