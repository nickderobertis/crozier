

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ChatRecord(UniversalBaseModel):
    conn_id: str
    context_strategy: typing.Optional[str] = None
    prompt_template: typing.Optional[str] = None
    attack_module: typing.Optional[str] = None
    metric: typing.Optional[str] = None
    prompt: str
    prepared_prompt: str
    system_prompt: typing.Optional[str] = None
    predicted_result: str
    duration: str
    prompt_time: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
