

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .voice_ace_step_list_loras_response_loras_item_ckpts_item import VoiceAceStepListLorasResponseLorasItemCkptsItem


class VoiceAceStepListLorasResponseLorasItem(UniversalBaseModel):
    exp: str
    ckpts: typing.List[VoiceAceStepListLorasResponseLorasItemCkptsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
