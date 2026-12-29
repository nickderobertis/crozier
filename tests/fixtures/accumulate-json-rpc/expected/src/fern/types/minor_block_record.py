

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .minor_block_record_entries import MinorBlockRecordEntries
from .minor_block_record_record_type import MinorBlockRecordRecordType
from .time import Time
from .url import Url


class MinorBlockRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[MinorBlockRecordRecordType],
        FieldMetadata(alias="recordType"),
        pydantic.Field(alias="recordType"),
    ] = None
    index: typing.Optional[int] = None
    time: typing.Optional[Time] = None
    source: typing.Optional[Url] = None
    entries: typing.Optional[MinorBlockRecordEntries] = None
    anchored: typing.Optional["MinorBlockRecordAnchored"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .minor_block_record_anchored import MinorBlockRecordAnchored

update_forward_refs(MinorBlockRecord, MinorBlockRecordAnchored=MinorBlockRecordAnchored)
