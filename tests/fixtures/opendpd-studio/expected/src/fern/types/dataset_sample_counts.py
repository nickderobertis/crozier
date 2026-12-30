

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DatasetSampleCounts(UniversalBaseModel):
    counts: typing.Dict[str, int]
    dataset_id: str
    guard_samples: int
    sample_rate_hz: typing.Optional[float] = None
    total_samples: int
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
