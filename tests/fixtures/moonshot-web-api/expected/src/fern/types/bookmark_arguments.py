

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BookmarkArguments(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: str
    prompt: str
    prepared_prompt: str
    response: str
    context_strategy: str
    prompt_template: str
    attack_module: str
    metric: str
    bookmark_time: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
