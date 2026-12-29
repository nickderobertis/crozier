

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .embedding_issue_action import EmbeddingIssueAction
from .embedding_issue_reason import EmbeddingIssueReason
from .embedding_issue_state import EmbeddingIssueState


class EmbeddingIssue(UniversalBaseModel):
    action: typing.Optional[EmbeddingIssueAction] = None
    reason: EmbeddingIssueReason
    rows: int
    state: EmbeddingIssueState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
