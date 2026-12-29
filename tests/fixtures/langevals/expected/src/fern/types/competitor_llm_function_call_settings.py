

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .competitor_llm_function_call_settings_model import CompetitorLlmFunctionCallSettingsModel


class CompetitorLlmFunctionCallSettings(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of your company
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of what your company is specializing at
    """

    competitors: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The competitors that must not be mentioned.
    """

    model: typing.Optional[CompetitorLlmFunctionCallSettingsModel] = pydantic.Field(default=None)
    """
    The model to use for evaluation
    """

    max_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max tokens allowed for evaluation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
