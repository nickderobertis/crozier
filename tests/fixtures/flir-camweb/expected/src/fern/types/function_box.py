

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .function_parameters import FunctionParameters


class FunctionBox(FunctionParameters):
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    x: typing.Optional[int] = None
    y: typing.Optional[int] = None
    width: typing.Optional[int] = None
    height: typing.Optional[int] = None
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
    calc_iso: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcIso"), pydantic.Field(alias="calcIso")
    ] = None
    calc_free_form_mask: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="calcFreeFormMask"), pydantic.Field(alias="calcFreeFormMask")
    ] = None
    free_form_mask: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="freeFormMask"), pydantic.Field(alias="freeFormMask")
    ] = None
    max_x: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxX"), pydantic.Field(alias="maxX")
    ] = None
    max_y: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxY"), pydantic.Field(alias="maxY")
    ] = None
    max_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxT"), pydantic.Field(alias="maxT")
    ] = None
    max_valid: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxValid"), pydantic.Field(alias="maxValid")
    ] = None
    min_x: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minX"), pydantic.Field(alias="minX")
    ] = None
    min_y: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minY"), pydantic.Field(alias="minY")
    ] = None
    min_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minT"), pydantic.Field(alias="minT")
    ] = None
    min_valid: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minValid"), pydantic.Field(alias="minValid")
    ] = None
    avg_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="avgT"), pydantic.Field(alias="avgT")
    ] = None
    avg_valid: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="avgValid"), pydantic.Field(alias="avgValid")
    ] = None
    iso_t: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="isoT"), pydantic.Field(alias="isoT")
    ] = None
    iso_valid: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="isoValid"), pydantic.Field(alias="isoValid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
