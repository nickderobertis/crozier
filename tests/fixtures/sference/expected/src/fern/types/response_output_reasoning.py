

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_reasoning_summary_part import ResponseReasoningSummaryPart


class ResponseOutputReasoning(UniversalBaseModel):
    id: str
    summary: typing.Optional[typing.List[ResponseReasoningSummaryPart]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
