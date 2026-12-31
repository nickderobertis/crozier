

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_sdk_compaction_events_item import SessionSdkCompactionEventsItem
from .session_sdk_model_usage_value import SessionSdkModelUsageValue
from .session_sdk_permission_denials_item import SessionSdkPermissionDenialsItem


class SessionSdk(UniversalBaseModel):
    session_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sessionId"), pydantic.Field(alias="sessionId")
    ] = None
    model: typing.Optional[str] = None
    tools: typing.Optional[typing.List[str]] = None
    model_usage: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, SessionSdkModelUsageValue]],
        FieldMetadata(alias="modelUsage"),
        pydantic.Field(alias="modelUsage"),
    ] = None
    total_cost_usd: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="totalCostUsd"), pydantic.Field(alias="totalCostUsd")
    ] = None
    duration_ms: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationMs"), pydantic.Field(alias="durationMs")
    ] = None
    duration_api_ms: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationApiMs"), pydantic.Field(alias="durationApiMs")
    ] = None
    num_turns: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="numTurns"), pydantic.Field(alias="numTurns")
    ] = None
    compaction_events: typing_extensions.Annotated[
        typing.Optional[typing.List[SessionSdkCompactionEventsItem]],
        FieldMetadata(alias="compactionEvents"),
        pydantic.Field(alias="compactionEvents"),
    ] = None
    permission_denials: typing_extensions.Annotated[
        typing.Optional[typing.List[SessionSdkPermissionDenialsItem]],
        FieldMetadata(alias="permissionDenials"),
        pydantic.Field(alias="permissionDenials"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
