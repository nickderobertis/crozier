

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_input_tokens_details import ResponseInputTokensDetails
from .response_output_tokens_details import ResponseOutputTokensDetails


class ResponseUsage(UniversalBaseModel):
    input_tokens: int
    output_tokens: int
    total_tokens: int
    input_tokens_details: typing.Optional[ResponseInputTokensDetails] = None
    output_tokens_details: typing.Optional[ResponseOutputTokensDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
