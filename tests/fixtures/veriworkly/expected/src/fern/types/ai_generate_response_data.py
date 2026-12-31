

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_generate_response_data_credits import AiGenerateResponseDataCredits
from .ai_generate_response_data_usage import AiGenerateResponseDataUsage


class AiGenerateResponseData(UniversalBaseModel):
    content: typing.Optional[str] = None
    usage: typing.Optional[AiGenerateResponseDataUsage] = None
    credits: typing.Optional[AiGenerateResponseDataCredits] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
