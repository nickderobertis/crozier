

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_surface_properties_execution_capabilities import AssistantApiSurfacePropertiesExecutionCapabilities
from .assistant_api_surface_properties_response_display_format import AssistantApiSurfacePropertiesResponseDisplayFormat


class AssistantApiSurfaceProperties(UniversalBaseModel):
    """
    Properties of the surface that are not hardware related or feature specific.
    """

    execution_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiSurfacePropertiesExecutionCapabilities],
        FieldMetadata(alias="executionCapabilities"),
        pydantic.Field(alias="executionCapabilities"),
    ] = None
    prefers_glanceable_ui: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="prefersGlanceableUi"),
        pydantic.Field(
            alias="prefersGlanceableUi",
            description="Indicates if the surface prefers glanceable UI when rendering Assistant response. (see go/mobile-dr-hbird-glanceable-comms-cuj for more context).",
        ),
    ] = None
    """
    Indicates if the surface prefers glanceable UI when rendering Assistant response. (see go/mobile-dr-hbird-glanceable-comms-cuj for more context).
    """

    response_display_format: typing_extensions.Annotated[
        typing.Optional[AssistantApiSurfacePropertiesResponseDisplayFormat],
        FieldMetadata(alias="responseDisplayFormat"),
        pydantic.Field(
            alias="responseDisplayFormat", description="If this field is unset, the response format is unknown"
        ),
    ] = None
    """
    If this field is unset, the response format is unknown
    """

    supports_multi_response: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsMultiResponse"),
        pydantic.Field(
            alias="supportsMultiResponse",
            description="If true, the client supports receiving multiple responses. See go/multiple-response-in-media-use-cases for more details.",
        ),
    ] = None
    """
    If true, the client supports receiving multiple responses. See go/multiple-response-in-media-use-cases for more details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
