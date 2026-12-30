

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1surface_identity_surface_type import (
    GoogleAssistantEmbeddedV1SurfaceIdentitySurfaceType,
)


class GoogleAssistantEmbeddedV1SurfaceIdentity(UniversalBaseModel):
    """
    Contains fields to identify the device which sent the request.
    """

    surface_type: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1SurfaceIdentitySurfaceType],
        FieldMetadata(alias="surfaceType"),
        pydantic.Field(alias="surfaceType", description="Surface type that the device identifies as."),
    ] = None
    """
    Surface type that the device identifies as.
    """

    user_agent_suffix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userAgentSuffix"),
        pydantic.Field(alias="userAgentSuffix", description="* Fully formed user agent suffix string."),
    ] = None
    """
    * Fully formed user agent suffix string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
