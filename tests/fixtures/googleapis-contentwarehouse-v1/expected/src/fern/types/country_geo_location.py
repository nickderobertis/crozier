

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .country_location_info import CountryLocationInfo


class CountryGeoLocation(UniversalBaseModel):
    """
    Stores one location and all meta-data associated with that location.
    """

    click_radius50percent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clickRadius50Percent"),
        pydantic.Field(
            alias="clickRadius50Percent",
            description="The radius (in miles) around the assigned location that the document gets 50% of its clicks.",
        ),
    ] = None
    """
    The radius (in miles) around the assigned location that the document gets 50% of its clicks.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence on the location. Ranges in [0.0, 1.0]. Cleared during index creation.
    """

    confidence_percent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="confidencePercent"),
        pydantic.Field(
            alias="confidencePercent",
            description="Confidence mapped to [0, 100]. Converted to integer for efficient storage. Populated during index creation.",
        ),
    ] = None
    """
    Confidence mapped to [0, 100]. Converted to integer for efficient storage. Populated during index creation.
    """

    internal_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="internalId"),
        pydantic.Field(
            alias="internalId",
            description="Used for compressed docloc data. In compressed data, instead of location_info, only an integer ID for that LocationInfo is stored. A separate lookup table is used to get full LocationInfo from the internal ID.",
        ),
    ] = None
    """
    Used for compressed docloc data. In compressed data, instead of location_info, only an integer ID for that LocationInfo is stored. A separate lookup table is used to get full LocationInfo from the internal ID.
    """

    location_info: typing_extensions.Annotated[
        typing.Optional[CountryLocationInfo], FieldMetadata(alias="locationInfo"), pydantic.Field(alias="locationInfo")
    ] = None
    propagated_from_a_subpage: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="propagatedFromASubpage"),
        pydantic.Field(
            alias="propagatedFromASubpage",
            description="True if this location is assigned to one of the subpages, and not to the page itself. If the total number of locations assigned to all the subpages of a page is small (usually up to 5), then that page also gets assigned those locations, and this flag is set for those locations.",
        ),
    ] = None
    """
    True if this location is assigned to one of the subpages, and not to the page itself. If the total number of locations assigned to all the subpages of a page is small (usually up to 5), then that page also gets assigned those locations, and this flag is set for those locations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
