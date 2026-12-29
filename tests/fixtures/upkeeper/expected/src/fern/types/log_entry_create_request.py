

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class LogEntryCreateRequest(UniversalBaseModel):
    tracked_item_id: typing_extensions.Annotated[
        int, FieldMetadata(alias="trackedItemId"), pydantic.Field(alias="trackedItemId")
    ]
    action: str
    notes: typing.Optional[str] = None
    details: "JsonDictInput"
    performed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="performedAt"), pydantic.Field(alias="performedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .json_dict_input import JsonDictInput
from .json_value_input import JsonValueInput

update_forward_refs(LogEntryCreateRequest, JsonDictInput=JsonDictInput, JsonValueInput=JsonValueInput)
