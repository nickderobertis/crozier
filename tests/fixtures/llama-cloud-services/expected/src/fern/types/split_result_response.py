

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .split_segment_response import SplitSegmentResponse


class SplitResultResponse(UniversalBaseModel):
    """
    Result of a completed split job.
    """

    segments: typing.List[SplitSegmentResponse] = pydantic.Field()
    """
    List of document segments.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
