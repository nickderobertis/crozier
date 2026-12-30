

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SyntheticSuiteRequest(UniversalBaseModel):
    prefix: typing.Optional[str] = None
    repeats: typing.Optional[int] = None
    samples_per_capture: typing.Optional[int] = None
    seed: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
