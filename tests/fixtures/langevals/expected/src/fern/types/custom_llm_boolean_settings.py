

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_llm_boolean_settings_model import CustomLlmBooleanSettingsModel


class CustomLlmBooleanSettings(UniversalBaseModel):
    model: typing.Optional[CustomLlmBooleanSettingsModel] = pydantic.Field(default=None)
    """
    The model to use for evaluation
    """

    prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    The system prompt to use for the LLM to run the evaluation
    """

    max_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of tokens allowed for evaluation, a too high number can be costly. Entries above this amount will be skipped.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
