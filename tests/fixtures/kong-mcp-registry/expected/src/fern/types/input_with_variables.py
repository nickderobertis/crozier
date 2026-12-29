

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .input import Input


class InputWithVariables(Input):
    variables: typing.Optional[typing.Dict[str, Input]] = pydantic.Field(default=None)
    """
    A map of variable names to their values. Keys in the input `value` that are wrapped in `{curly_braces}` will be replaced with the corresponding variable values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
