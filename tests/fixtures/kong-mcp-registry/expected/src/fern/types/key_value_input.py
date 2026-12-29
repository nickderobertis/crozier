

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .input_with_variables import InputWithVariables


class KeyValueInput(InputWithVariables):
    name: str = pydantic.Field()
    """
    Name of the header or environment variable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
