

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .clarification_question_snapshot import ClarificationQuestionSnapshot


class ClarificationRequestSnapshot(UniversalBaseModel):
    """
    Layer 1 equivalent of ``thread.snapshots.ClarificationRequestData``.

    A pending mid-run clarification, disclosed on ``run-status`` so a reload
    re-renders the questionnaire from authoritative state alone, never from a
    relay frame.
    """

    request_id: str
    questions: typing.Optional[typing.List[ClarificationQuestionSnapshot]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
