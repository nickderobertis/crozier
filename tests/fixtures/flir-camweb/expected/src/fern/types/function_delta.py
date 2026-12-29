

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .function_delta_res0 import FunctionDeltaRes0
from .function_delta_res1 import FunctionDeltaRes1
from .function_delta_type0 import FunctionDeltaType0
from .function_delta_type1 import FunctionDeltaType1
from .function_delta_value_valid import FunctionDeltaValueValid


class FunctionDelta(UniversalBaseModel):
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    id: typing.Optional[str] = None
    type0: typing.Optional[FunctionDeltaType0] = None
    id0: typing.Optional[str] = None
    res0: typing.Optional[FunctionDeltaRes0] = None
    type1: typing.Optional[FunctionDeltaType1] = None
    id1: typing.Optional[str] = None
    res1: typing.Optional[FunctionDeltaRes1] = None
    value_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="valueT"), pydantic.Field(alias="valueT")
    ] = None
    value_valid: typing_extensions.Annotated[
        typing.Optional[FunctionDeltaValueValid], FieldMetadata(alias="valueValid"), pydantic.Field(alias="valueValid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
