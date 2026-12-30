

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rescale_flag import RescaleFlag


class FeatureFlagsResult(UniversalBaseModel):
    count: typing.Optional[int] = None
    results: typing.Optional[typing.List[RescaleFlag]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
