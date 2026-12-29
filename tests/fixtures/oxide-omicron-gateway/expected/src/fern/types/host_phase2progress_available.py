

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .duration import Duration
from .host_phase2recovery_image_id import HostPhase2RecoveryImageId


class HostPhase2ProgressAvailable(UniversalBaseModel):
    age: Duration
    image_id: HostPhase2RecoveryImageId
    offset: int
    total_size: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
