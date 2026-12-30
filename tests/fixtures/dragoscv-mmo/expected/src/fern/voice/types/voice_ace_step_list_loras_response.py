

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .voice_ace_step_list_loras_response_loras_item import VoiceAceStepListLorasResponseLorasItem


class VoiceAceStepListLorasResponse(UniversalBaseModel):
    loras: typing.List[VoiceAceStepListLorasResponseLorasItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
