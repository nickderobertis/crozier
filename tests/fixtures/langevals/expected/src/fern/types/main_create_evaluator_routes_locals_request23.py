

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_guard_entry import LlamaGuardEntry
from .llama_guard_settings import LlamaGuardSettings


class MainCreateEvaluatorRoutesLocalsRequest23(UniversalBaseModel):
    data: typing.List[LlamaGuardEntry] = pydantic.Field()
    """
    List of entries to be evaluated, check the field type for the necessary keys
    """

    settings: typing.Optional[LlamaGuardSettings] = pydantic.Field(default=None)
    """
    Evaluator settings, check the field type for what settings this evaluator supports
    """

    env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Optional environment variables to override the server ones
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
