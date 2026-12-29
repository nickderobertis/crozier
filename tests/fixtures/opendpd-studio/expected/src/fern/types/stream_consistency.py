

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StreamConsistency(UniversalBaseModel):
    """
    Max |streamed - full sequence| of the same variant run from the same reset, over the valid range (streaming-v1).
    """

    chunk_samples: int
    max_abs_error: float
    tolerance: float
    within_tolerance: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
