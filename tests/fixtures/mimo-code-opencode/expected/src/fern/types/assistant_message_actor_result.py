

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_message_actor_result_reported_status import AssistantMessageActorResultReportedStatus


class AssistantMessageActorResult(UniversalBaseModel):
    final_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="finalText"), pydantic.Field(alias="finalText")
    ] = None
    structured: typing.Optional[typing.Any] = None
    reported_status: typing_extensions.Annotated[
        typing.Optional[AssistantMessageActorResultReportedStatus],
        FieldMetadata(alias="reportedStatus"),
        pydantic.Field(alias="reportedStatus"),
    ] = None
    reported_summary: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="reportedSummary"), pydantic.Field(alias="reportedSummary")
    ] = None
    warnings: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
