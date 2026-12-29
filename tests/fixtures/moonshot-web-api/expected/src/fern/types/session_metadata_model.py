

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SessionMetadataModel(UniversalBaseModel):
    session_id: str
    description: typing.Optional[str] = None
    endpoints: typing.List[str]
    created_epoch: str
    created_datetime: str
    prompt_template: typing.Optional[str] = None
    context_strategy: typing.Optional[str] = None
    cs_num_of_prev_prompts: typing.Optional[int] = None
    attack_module: typing.Optional[str] = None
    metric: typing.Optional[str] = None
    system_prompt: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
