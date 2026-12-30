

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_maps_places import GoogleMapsPlaces
from .google_maps_routing import GoogleMapsRouting


class GoogleMapsGroundingTypes(UniversalBaseModel):
    """
    Defines the types of Google Maps grounding that can be enabled and their configurations.

    This data type is not supported in Gemini API.
    """

    places: typing.Optional[GoogleMapsPlaces] = pydantic.Field(default=None)
    """
    Optional. Enables grounding with Google Maps Places. This is the default grounding type when no `GroundingTypes` are specified.
    """

    routing: typing.Optional[GoogleMapsRouting] = pydantic.Field(default=None)
    """
    Optional. Enables grounding with Google Maps Routing APIs (ComputeRoutes and SearchAlongRoute).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
