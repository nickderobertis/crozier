

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSupportedClientOpSupportedExecution(UniversalBaseModel):
    """
    Additional properties that client can support for executing the client op. They are surface-specific execution properties and are unrelated to the execution model.
    """

    supports_partial_fulfillment: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsPartialFulfillment"),
        pydantic.Field(
            alias="supportsPartialFulfillment",
            description="ClientOp execution supports special rendering behavior while the user is in the middle of expressing their query. This behavior includes: 1) New partial output always over-writes prior partial output. 2) Canceling the interaction removes partial fulfilment from any user visible interaction history. If this is true, whether to apply the special rendering behavior will be determined by PartialFulfillmentRenderingParams. More details can be found at go/ma-natcon-pf-api.",
        ),
    ] = None
    """
    ClientOp execution supports special rendering behavior while the user is in the middle of expressing their query. This behavior includes: 1) New partial output always over-writes prior partial output. 2) Canceling the interaction removes partial fulfilment from any user visible interaction history. If this is true, whether to apply the special rendering behavior will be determined by PartialFulfillmentRenderingParams. More details can be found at go/ma-natcon-pf-api.
    """

    supports_synchronous_execution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsSynchronousExecution"),
        pydantic.Field(
            alias="supportsSynchronousExecution",
            description="Client can support synchronous execution of the client op. For tts.OUTPUT client op it means that client would honor |synchronous_playback_args| argument. Please see more at go/synchronous-sounds-design.",
        ),
    ] = None
    """
    Client can support synchronous execution of the client op. For tts.OUTPUT client op it means that client would honor |synchronous_playback_args| argument. Please see more at go/synchronous-sounds-design.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
