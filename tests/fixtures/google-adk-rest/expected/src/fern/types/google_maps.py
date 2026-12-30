

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .auth_config import AuthConfig
from .google_maps_grounding_types import GoogleMapsGroundingTypes


class GoogleMaps(UniversalBaseModel):
    """
    Tool to retrieve knowledge from Google Maps.
    """

    auth_config: typing_extensions.Annotated[
        typing.Optional[AuthConfig],
        FieldMetadata(alias="authConfig"),
        pydantic.Field(
            alias="authConfig",
            description="The authentication config to access the API. Only API key is supported. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    The authentication config to access the API. Only API key is supported. This field is not supported in Gemini API.
    """

    enable_widget: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableWidget"),
        pydantic.Field(
            alias="enableWidget",
            description="Deprecated. The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and no longer has any effect once removed. Optional. Whether to return a widget context token in the GroundingMetadata of the response.",
        ),
    ] = None
    """
    Deprecated. The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and no longer has any effect once removed. Optional. Whether to return a widget context token in the GroundingMetadata of the response.
    """

    grounding_types: typing_extensions.Annotated[
        typing.Optional[GoogleMapsGroundingTypes],
        FieldMetadata(alias="groundingTypes"),
        pydantic.Field(
            alias="groundingTypes",
            description="Optional. Specifies the types of Google Maps grounding to enable. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. Specifies the types of Google Maps grounding to enable. This field is not supported in Gemini API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
