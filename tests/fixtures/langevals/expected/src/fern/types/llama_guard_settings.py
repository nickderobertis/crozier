

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_guard_settings_evaluate import LlamaGuardSettingsEvaluate
from .llama_guard_settings_model import LlamaGuardSettingsModel


class LlamaGuardSettings(UniversalBaseModel):
    policy: typing.Optional[str] = pydantic.Field(default=None)
    """
    The policy to enforce, described into rules of what it 'Should not' and what it 'Can' do (max 768 tokens)
    """

    evaluate: typing.Optional[LlamaGuardSettingsEvaluate] = pydantic.Field(default=None)
    """
    Choose if only the user input, the LLM output, or both should be evaluated. When choosing both, if the LLM replies in a safe manner, the evaluation will be considered safe.
    """

    model: typing.Optional[LlamaGuardSettingsModel] = pydantic.Field(default=None)
    """
    The provider to use for evaluation. Only CloudFlare AI workers is supported for now.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
