

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OpenAiModerationCategories(UniversalBaseModel):
    harassment: typing.Optional[bool] = None
    harassment_threatening: typing.Optional[bool] = None
    hate: typing.Optional[bool] = None
    hate_threatening: typing.Optional[bool] = None
    self_harm: typing.Optional[bool] = None
    self_harm_instructions: typing.Optional[bool] = None
    self_harm_intent: typing.Optional[bool] = None
    sexual: typing.Optional[bool] = None
    sexual_minors: typing.Optional[bool] = None
    violence: typing.Optional[bool] = None
    violence_graphic: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
