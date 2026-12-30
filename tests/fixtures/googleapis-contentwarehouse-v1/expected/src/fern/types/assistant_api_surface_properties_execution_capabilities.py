

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSurfacePropertiesExecutionCapabilities(UniversalBaseModel):
    """
    Describes the capabilities that are related to the execution of client ops on the device.
    """

    supports_client_op_preloading: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsClientOpPreloading"),
        pydantic.Field(
            alias="supportsClientOpPreloading",
            description="Completes the preloading ie., sets up the stage for the execution of client ops on the device while the previous conv delta is being executed. Refer to go/preload-convdelta for more information.",
        ),
    ] = None
    """
    Completes the preloading ie., sets up the stage for the execution of client ops on the device while the previous conv delta is being executed. Refer to go/preload-convdelta for more information.
    """

    supports_non_finalized_responses: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsNonFinalizedResponses"),
        pydantic.Field(
            alias="supportsNonFinalizedResponses",
            description="A value of true indicates that the client supports streaming of non-finalized responses by use of ClientExecutionParams.response_stream_id. and ClientExecutionParams.to_be_finalized.",
        ),
    ] = None
    """
    A value of true indicates that the client supports streaming of non-finalized responses by use of ClientExecutionParams.response_stream_id. and ClientExecutionParams.to_be_finalized.
    """

    supports_non_materialized_interactions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsNonMaterializedInteractions"),
        pydantic.Field(
            alias="supportsNonMaterializedInteractions",
            description="If true, the client supports receiving non-materialized interactions (go/as-streaming-protocol-nm).",
        ),
    ] = None
    """
    If true, the client supports receiving non-materialized interactions (go/as-streaming-protocol-nm).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
