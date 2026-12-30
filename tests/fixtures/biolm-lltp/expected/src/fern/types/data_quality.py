

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DataQuality(UniversalBaseModel):
    qc_passed: bool
    controls_passed: typing.Optional[bool] = None
    qc_flags: typing.Optional[typing.List[str]] = None
    training_eligible: typing.Optional[bool] = None
    training_weight: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
