

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_transcript_response_transcript_item import WorkflowTranscriptResponseTranscriptItem


class WorkflowTranscriptResponse(UniversalBaseModel):
    run_id: typing_extensions.Annotated[str, FieldMetadata(alias="runID"), pydantic.Field(alias="runID")]
    transcript: typing.List[WorkflowTranscriptResponseTranscriptItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
