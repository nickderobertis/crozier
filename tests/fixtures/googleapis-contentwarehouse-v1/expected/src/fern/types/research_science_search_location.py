

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_science_search_location_location_source import ResearchScienceSearchLocationLocationSource


class ResearchScienceSearchLocation(UniversalBaseModel):
    """
    Describes the spatial information about a value in spatial-coverage definition of a dataset. Next ID: 9
    """

    box_coordinates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="boxCoordinates"),
        pydantic.Field(
            alias="boxCoordinates",
            description='Coordinates of the corners of the polygon in the form "lat1 long1 lat2 long2"',
        ),
    ] = None
    """
    Coordinates of the corners of the polygon in the form "lat1 long1 lat2 long2"
    """

    circle_coordinates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="circleCoordinates"),
        pydantic.Field(
            alias="circleCoordinates",
            description='Coordinates for the circle area defined by its center and radius: "lat long, radius"',
        ),
    ] = None
    """
    Coordinates for the circle area defined by its center and radius: "lat long, radius"
    """

    contained_in_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="containedInMid"),
        pydantic.Field(alias="containedInMid", description="mids for locations that contain loctions in ."),
    ] = None
    """
    mids for locations that contain loctions in .
    """

    location_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="locationMid"),
        pydantic.Field(
            alias="locationMid",
            description="mids for locations covering the dataset, contained in the . A region may contain multiple locations that are identified by mids.",
        ),
    ] = None
    """
    mids for locations covering the dataset, contained in the . A region may contain multiple locations that are identified by mids.
    """

    location_mid_label: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="locationMidLabel"),
        pydantic.Field(
            alias="locationMidLabel", description="Labels (in the preferred language of the dataset) for the mids in ."
        ),
    ] = None
    """
    Labels (in the preferred language of the dataset) for the mids in .
    """

    location_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="locationName"),
        pydantic.Field(alias="locationName", description="The original name for the area covered by the dataset."),
    ] = None
    """
    The original name for the area covered by the dataset.
    """

    location_source: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchLocationLocationSource],
        FieldMetadata(alias="locationSource"),
        pydantic.Field(alias="locationSource"),
    ] = None
    point_coordinates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pointCoordinates"),
        pydantic.Field(
            alias="pointCoordinates", description='Latitude and longitude for a single point in the form of "lat,long".'
        ),
    ] = None
    """
    Latitude and longitude for a single point in the form of "lat,long".
    """

    unformatted_coordinates: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="unformattedCoordinates"),
        pydantic.Field(alias="unformattedCoordinates", description="Unformatted coordinates describing the region."),
    ] = None
    """
    Unformatted coordinates describing the region.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
