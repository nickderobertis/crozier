

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_sdk_compaction_events_item_trigger import SessionSdkCompactionEventsItemTrigger


class SessionSdkCompactionEventsItem(UniversalBaseModel):
    trigger: SessionSdkCompactionEventsItemTrigger
    pre_tokens: typing_extensions.Annotated[float, FieldMetadata(alias="preTokens"), pydantic.Field(alias="preTokens")]
    timestamp: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
