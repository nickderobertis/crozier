

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kling_lip_sync_input_object_three_mode import KlingLipSyncInputObjectThreeMode


class KlingLipSyncInputObjectThree(UniversalBaseModel):
    mode: typing.Optional[KlingLipSyncInputObjectThreeMode] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
