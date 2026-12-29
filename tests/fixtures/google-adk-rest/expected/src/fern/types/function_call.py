

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .partial_arg import PartialArg


class FunctionCall(UniversalBaseModel):
    """
    A predicted FunctionCall returned from the model that contains a string representing the FunctionDeclaration.name and a structured JSON object containing the parameters and their values.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The unique id of the function call. If populated, the client to execute the `function_call` and return the response with the matching `id`.
    """

    args: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Optional. The function parameters and values in JSON object format. See FunctionDeclaration.parameters for parameter details.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The name of the function to call. Matches FunctionDeclaration.name.
    """

    partial_args: typing_extensions.Annotated[
        typing.Optional[typing.List[PartialArg]],
        FieldMetadata(alias="partialArgs"),
        pydantic.Field(
            alias="partialArgs",
            description="Optional. The partial argument value of the function call. If provided, represents the arguments/fields that are streamed incrementally. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. The partial argument value of the function call. If provided, represents the arguments/fields that are streamed incrementally. This field is not supported in Gemini API.
    """

    will_continue: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="willContinue"),
        pydantic.Field(
            alias="willContinue",
            description="Optional. Whether this is the last part of the FunctionCall. If true, another partial message for the current FunctionCall is expected to follow. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. Whether this is the last part of the FunctionCall. If true, another partial message for the current FunctionCall is expected to follow. This field is not supported in Gemini API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
