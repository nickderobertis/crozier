

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .major_block_record_minor_blocks import MajorBlockRecordMinorBlocks
from .major_block_record_record_type import MajorBlockRecordRecordType
from .time import Time


class MajorBlockRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[MajorBlockRecordRecordType],
        FieldMetadata(alias="recordType"),
        pydantic.Field(alias="recordType"),
    ] = None
    index: typing.Optional[int] = None
    time: typing.Optional[Time] = None
    minor_blocks: typing_extensions.Annotated[
        typing.Optional[MajorBlockRecordMinorBlocks],
        FieldMetadata(alias="minorBlocks"),
        pydantic.Field(alias="minorBlocks"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(MajorBlockRecord)
