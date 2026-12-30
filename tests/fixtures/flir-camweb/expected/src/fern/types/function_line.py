

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .function_line_avg_valid import FunctionLineAvgValid
from .function_line_max_valid import FunctionLineMaxValid
from .function_line_min_valid import FunctionLineMinValid
from .function_line_temp_valid import FunctionLineTempValid
from .function_parameters import FunctionParameters


class FunctionLine(FunctionParameters):
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    x1: typing.Optional[int] = None
    y1: typing.Optional[int] = None
    x2: typing.Optional[int] = None
    y2: typing.Optional[int] = None
    min_x: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minX"), pydantic.Field(alias="minX")
    ] = None
    min_y: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minY"), pydantic.Field(alias="minY")
    ] = None
    max_x: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxX"), pydantic.Field(alias="maxX")
    ] = None
    max_y: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxY"), pydantic.Field(alias="maxY")
    ] = None
    id: typing.Optional[str] = None
    avg_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="avgT"), pydantic.Field(alias="avgT")
    ] = None
    avg_valid: typing_extensions.Annotated[
        typing.Optional[FunctionLineAvgValid], FieldMetadata(alias="avgValid"), pydantic.Field(alias="avgValid")
    ] = None
    min_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minT"), pydantic.Field(alias="minT")
    ] = None
    min_valid: typing_extensions.Annotated[
        typing.Optional[FunctionLineMinValid], FieldMetadata(alias="minValid"), pydantic.Field(alias="minValid")
    ] = None
    max_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxT"), pydantic.Field(alias="maxT")
    ] = None
    max_valid: typing_extensions.Annotated[
        typing.Optional[FunctionLineMaxValid], FieldMetadata(alias="maxValid"), pydantic.Field(alias="maxValid")
    ] = None
    temp_valid: typing_extensions.Annotated[
        typing.Optional[FunctionLineTempValid], FieldMetadata(alias="tempValid"), pydantic.Field(alias="tempValid")
    ] = None
    temp_array: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="tempArray"), pydantic.Field(alias="tempArray")
    ] = None
    calc_max_temp: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcMaxTemp"), pydantic.Field(alias="calcMaxTemp")
    ] = None
    calc_max_pos: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcMaxPos"), pydantic.Field(alias="calcMaxPos")
    ] = None
    calc_min_temp: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcMinTemp"), pydantic.Field(alias="calcMinTemp")
    ] = None
    calc_min_pos: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcMinPos"), pydantic.Field(alias="calcMinPos")
    ] = None
    calc_avg: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcAvg"), pydantic.Field(alias="calcAvg")
    ] = None
    calc_cursor: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcCursor"), pydantic.Field(alias="calcCursor")
    ] = None
    calc_temp_array: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcTempArray"), pydantic.Field(alias="calcTempArray")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
