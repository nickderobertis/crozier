

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .embedding_issue_row_reason import EmbeddingIssueRowReason


class EmbeddingIssueRow(UniversalBaseModel):
    reason: EmbeddingIssueRowReason
    source_key: typing.Dict[str, typing.Any]
    work_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
