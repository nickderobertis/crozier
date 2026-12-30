

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .function_response_part import FunctionResponsePart
from .function_response_scheduling import FunctionResponseScheduling


class FunctionResponse(UniversalBaseModel):
    """
    The result output from a FunctionCall that contains a string representing the FunctionDeclaration.name and a structured JSON object containing any output from the function is used as context to the model.

    This should contain the result of a `FunctionCall` made based on model
    prediction.
    """

    will_continue: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="willContinue"),
        pydantic.Field(
            alias="willContinue",
            description="Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. Signals that function call continues, and more responses will be returned, turning the function call into a generator. Is only applicable to NON_BLOCKING function calls, is ignored otherwise. If set to false, future responses will not be considered. It is allowed to return empty `response` with `will_continue=False` to signal that the function call is finished. This may still trigger the model generation. To avoid triggering the generation and finish the function call, additionally set `scheduling` to `SILENT`. This field is not supported in Vertex AI.
    """

    scheduling: typing.Optional[FunctionResponseScheduling] = pydantic.Field(default=None)
    """
    Optional. Specifies how the response should be scheduled in the conversation. Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults to WHEN_IDLE.
    """

    parts: typing.Optional[typing.List[FunctionResponsePart]] = pydantic.Field(default=None)
    """
    Optional. Ordered `Parts` that constitute a function response. Parts may have different IANA MIME types.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The id of the function call this response is for. Populated by the client to match the corresponding function call `id`.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The name of the function to call. Matches FunctionDeclaration.name and FunctionCall.name.
    """

    response: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Required. The function response in JSON object format. Use "output" key to specify function output and "error" key to specify error details (if any). If "output" and "error" keys are not specified, then whole "response" is treated as function output.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
