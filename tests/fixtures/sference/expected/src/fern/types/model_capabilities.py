

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capability_flag import CapabilityFlag
from .thinking_capability import ThinkingCapability


class ModelCapabilities(UniversalBaseModel):
    image_input: typing.Optional[CapabilityFlag] = None
    pdf_input: typing.Optional[CapabilityFlag] = None
    thinking: typing.Optional[ThinkingCapability] = None
    tools: typing.Optional[CapabilityFlag] = None
    dimensions: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
