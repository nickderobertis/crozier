

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreateBatchCompletionsV1RequestContent(UniversalBaseModel):
    prompts: typing.List[str]
    max_new_tokens: int
    temperature: float
    stop_sequences: typing.Optional[typing.List[str]] = None
    return_token_log_probs: typing.Optional[bool] = None
    presence_penalty: typing.Optional[float] = None
    frequency_penalty: typing.Optional[float] = None
    top_k: typing.Optional[int] = None
    top_p: typing.Optional[float] = None
    skip_special_tokens: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
