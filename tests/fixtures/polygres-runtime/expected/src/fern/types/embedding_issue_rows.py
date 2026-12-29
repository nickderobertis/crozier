

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .embedding_issue_row import EmbeddingIssueRow


class EmbeddingIssueRows(UniversalBaseModel):
    next_cursor: typing.Optional[str] = None
    rows: typing.List[EmbeddingIssueRow]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
