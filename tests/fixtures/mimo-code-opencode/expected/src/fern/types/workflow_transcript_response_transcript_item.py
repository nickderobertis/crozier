

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workflow_transcript_response_transcript_item_kind import WorkflowTranscriptResponseTranscriptItemKind


class WorkflowTranscriptResponseTranscriptItem(UniversalBaseModel):
    kind: WorkflowTranscriptResponseTranscriptItemKind
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
