

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .example_word_count_entry import ExampleWordCountEntry
from .example_word_count_settings import ExampleWordCountSettings


class MainCreateEvaluatorRoutesLocalsRequest12(UniversalBaseModel):
    data: typing.List[ExampleWordCountEntry] = pydantic.Field()
    """
    List of entries to be evaluated, check the field type for the necessary keys
    """

    settings: typing.Optional[ExampleWordCountSettings] = pydantic.Field(default=None)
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
