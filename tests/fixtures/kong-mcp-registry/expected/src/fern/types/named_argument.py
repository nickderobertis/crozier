

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .input_with_variables import InputWithVariables
from .named_argument_type import NamedArgumentType


class NamedArgument(InputWithVariables):
    """
    A command-line `--flag={value}`.
    """

    type: NamedArgumentType
    name: str = pydantic.Field()
    """
    The flag name, including any leading dashes.
    """

    is_repeated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRepeated"),
        pydantic.Field(alias="isRepeated", description="Whether the argument can be repeated multiple times."),
    ] = None
    """
    Whether the argument can be repeated multiple times.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
