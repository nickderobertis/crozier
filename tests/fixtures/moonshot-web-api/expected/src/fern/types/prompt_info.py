

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_record import ChatRecord


class PromptInfo(UniversalBaseModel):
    current_runner_id: str
    current_chats: typing.Dict[str, typing.List[ChatRecord]]
    current_batch_size: int
    current_status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
