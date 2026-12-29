

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .input_format import InputFormat


class Input(UniversalBaseModel):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of the input, which clients can use to provide context to the user.
    """

    is_required: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isRequired"), pydantic.Field(alias="isRequired")
    ] = None
    format: typing.Optional[InputFormat] = pydantic.Field(default=None)
    """
    Specifies the input format. Supported values include `filepath`, which should be interpreted as a file on the user's filesystem.
    
    When the input is converted to a string, booleans should be represented by the strings "true" and "false", and numbers should be represented as decimal values.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value for the input. If this is not set, the user may be prompted to provide a value. If a value is set, it should not be configurable by end users.
    
    Identifiers wrapped in `{curly_braces}` will be replaced with the corresponding properties from the input `variables` map. If an identifier in braces is not found in `variables`, or if `variables` is not provided, the `{curly_braces}` substring should remain unchanged.
    """

    is_secret: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSecret"),
        pydantic.Field(
            alias="isSecret",
            description="Indicates whether the input is a secret value (e.g., password, token). If true, clients should handle the value securely.",
        ),
    ] = None
    """
    Indicates whether the input is a secret value (e.g., password, token). If true, clients should handle the value securely.
    """

    default: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default value for the input.  This should be a valid value for the input.  If you want to provide input examples or guidance, use the `placeholder` field instead.
    """

    placeholder: typing.Optional[str] = pydantic.Field(default=None)
    """
    A placeholder for the input to be displaying during configuration. This is used to provide examples or guidance about the expected form or content of the input.
    """

    choices: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of possible values for the input. If provided, the user must select one of these values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
