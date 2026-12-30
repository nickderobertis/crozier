

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .error_record_record_type import ErrorRecordRecordType


class ErrorRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[ErrorRecordRecordType], FieldMetadata(alias="recordType"), pydantic.Field(alias="recordType")
    ] = None
    value: typing.Optional["Error"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .error import Error

update_forward_refs(ErrorRecord, Error=Error)
