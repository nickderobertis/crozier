

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .llm_parameters import LlmParameters
from .preset_retrieval_params import PresetRetrievalParams


class ChatData(UniversalBaseModel):
    retrieval_parameters: typing.Optional[PresetRetrievalParams] = None
    llm_parameters: typing.Optional[LlmParameters] = None
    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ChatData)
