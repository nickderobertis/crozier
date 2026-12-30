

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_entry_range_query_type import QueryEntryRangeQueryType
from .range_options import RangeOptions


class QueryEntryRange(UniversalBaseModel):
    query_type: typing_extensions.Annotated[
        QueryEntryRangeQueryType, FieldMetadata(alias="queryType"), pydantic.Field(alias="queryType")
    ]
    minor: typing.Optional[int] = None
    major: typing.Optional[int] = None
    minor_range: typing_extensions.Annotated[
        typing.Optional[RangeOptions], FieldMetadata(alias="minorRange"), pydantic.Field(alias="minorRange")
    ] = None
    major_range: typing_extensions.Annotated[
        typing.Optional[RangeOptions], FieldMetadata(alias="majorRange"), pydantic.Field(alias="majorRange")
    ] = None
    entry_range: typing_extensions.Annotated[
        typing.Optional[RangeOptions], FieldMetadata(alias="entryRange"), pydantic.Field(alias="entryRange")
    ] = None
    omit_empty: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="omitEmpty"), pydantic.Field(alias="omitEmpty")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
