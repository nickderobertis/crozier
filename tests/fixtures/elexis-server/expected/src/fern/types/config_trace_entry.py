

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trace_entry import TraceEntry


class ConfigTraceEntry(UniversalBaseModel):
    contact_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contactId"), pydantic.Field(alias="contactId")
    ] = None
    key: typing.Optional[str] = None
    trace_entries: typing_extensions.Annotated[
        typing.Optional[typing.List[TraceEntry]],
        FieldMetadata(alias="traceEntries"),
        pydantic.Field(alias="traceEntries"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
