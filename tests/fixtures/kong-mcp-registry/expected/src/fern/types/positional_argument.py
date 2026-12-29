

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .input_with_variables import InputWithVariables


class PositionalArgument(InputWithVariables):
    """
    A positional input is a value inserted verbatim into the command line.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
