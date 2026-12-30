

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .tracked_item_response import TrackedItemResponse


class LogEntryExtraResponse(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]
    id: int
    tracked_item_id: typing_extensions.Annotated[
        int, FieldMetadata(alias="trackedItemId"), pydantic.Field(alias="trackedItemId")
    ]
    action: str
    notes: typing.Optional[str] = None
    performed_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="performedAt"), pydantic.Field(alias="performedAt")
    ]
    details: "JsonDictOutput"
    tags: typing.Optional[typing.List[str]] = None
    tracked_item: typing_extensions.Annotated[
        TrackedItemResponse, FieldMetadata(alias="trackedItem"), pydantic.Field(alias="trackedItem")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .json_dict_output import JsonDictOutput
from .json_value_output import JsonValueOutput

update_forward_refs(LogEntryExtraResponse, JsonDictOutput=JsonDictOutput, JsonValueOutput=JsonValueOutput)
