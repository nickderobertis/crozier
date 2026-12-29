

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .time import Time


class IndexEntryRecordValue(UniversalBaseModel):
    source: typing.Optional[int] = None
    anchor: typing.Optional[int] = None
    block_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="blockIndex"), pydantic.Field(alias="blockIndex")
    ] = None
    block_time: typing_extensions.Annotated[
        typing.Optional[Time], FieldMetadata(alias="blockTime"), pydantic.Field(alias="blockTime")
    ] = None
    root_index_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="rootIndexIndex"), pydantic.Field(alias="rootIndexIndex")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
