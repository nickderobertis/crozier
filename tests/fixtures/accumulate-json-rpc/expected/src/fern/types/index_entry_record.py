

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .index_entry_record_record_type import IndexEntryRecordRecordType
from .index_entry_record_value import IndexEntryRecordValue


class IndexEntryRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[IndexEntryRecordRecordType],
        FieldMetadata(alias="recordType"),
        pydantic.Field(alias="recordType"),
    ] = None
    value: typing.Optional[IndexEntryRecordValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
