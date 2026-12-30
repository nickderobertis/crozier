

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_protobuf import AssistantApiProtobuf
from .assistant_api_supported_client_op_supported_execution import AssistantApiSupportedClientOpSupportedExecution


class AssistantApiSupportedClientOp(UniversalBaseModel):
    """
    These are the set of ClientOps that are supported by the device.
    """

    client_op_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientOpName"),
        pydantic.Field(
            alias="clientOpName",
            description="This should be the same as the name of the SemanticClientOp that is supported.",
        ),
    ] = None
    """
    This should be the same as the name of the SemanticClientOp that is supported.
    """

    client_op_properties: typing_extensions.Annotated[
        typing.Optional[AssistantApiProtobuf],
        FieldMetadata(alias="clientOpProperties"),
        pydantic.Field(
            alias="clientOpProperties",
            description="The properties associated with the ClientOp. This proto should be associated with the client_op_name.",
        ),
    ] = None
    """
    The properties associated with the ClientOp. This proto should be associated with the client_op_name.
    """

    supported_execution: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedClientOpSupportedExecution],
        FieldMetadata(alias="supportedExecution"),
        pydantic.Field(alias="supportedExecution"),
    ] = None
    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    A version of 0 is the equivalent to not having support for that client_op type. Note that a client_op is also unsupported if it is not included at all in the list of supported client_ops.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
