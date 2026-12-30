

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_time_schedule_proto import GeostoreTimeScheduleProto
from .local_www_info_cluster_hours_source import LocalWwwInfoClusterHoursSource
from .postal_address import PostalAddress
from .telephone_number import TelephoneNumber


class LocalWwwInfoCluster(UniversalBaseModel):
    addr_fprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="addrFprint"), pydantic.Field(alias="addrFprint")
    ] = None
    annotation_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="annotationConfidence"),
        pydantic.Field(
            alias="annotationConfidence",
            description="Confidence score for business mention annotations which is copied from LocalEntityAnnotations::location_confidence.",
        ),
    ] = None
    """
    Confidence score for business mention annotations which is copied from LocalEntityAnnotations::location_confidence.
    """

    clusterdocid: typing.Optional[str] = None
    clusterid: typing.Optional[str] = None
    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Probability that this is the authority page of the business. Same as LocalListing.authority_page_probability, only set for pages with page_type_flags & AUTHORITY.
    """

    feature_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="featureType"),
        pydantic.Field(
            alias="featureType",
            description="Feature type for this listing, from LocalListing::info::related_feature. A geostore::FeatureProto::TypeCategory. Intended primarily to indicate POI-ness (i.e., TYPE_ESTABLISHMENT_POI).",
        ),
    ] = None
    """
    Feature type for this listing, from LocalListing::info::related_feature. A geostore::FeatureProto::TypeCategory. Intended primarily to indicate POI-ness (i.e., TYPE_ESTABLISHMENT_POI).
    """

    hours: typing.Optional[GeostoreTimeScheduleProto] = pydantic.Field(default=None)
    """
    Opening hours for the business, from Local attributes and/or extracted annotations.
    """

    hours_source: typing_extensions.Annotated[
        typing.Optional[LocalWwwInfoClusterHoursSource],
        FieldMetadata(alias="hoursSource"),
        pydantic.Field(alias="hoursSource"),
    ] = None
    include_in_index: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="includeInIndex"), pydantic.Field(alias="includeInIndex")
    ] = None
    is_plusbox: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPlusbox"),
        pydantic.Field(
            alias="isPlusbox",
            description="TODO(local-universal) Consider deleting is_plusbox once the new scheme that uses make_plusbox_visible rolled out.",
        ),
    ] = None
    """
    TODO(local-universal) Consider deleting is_plusbox once the new scheme that uses make_plusbox_visible rolled out.
    """

    latitude_e6: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="latitudeE6"), pydantic.Field(alias="latitudeE6")
    ] = None
    level: typing.Optional[int] = pydantic.Field(default=None)
    """
    DEPRECATED / NO LONGER WRITTEN. URL path level from actual references to this webpage.
    """

    longitude_e6: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="longitudeE6"), pydantic.Field(alias="longitudeE6")
    ] = None
    make_plusbox_visible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="makePlusboxVisible"),
        pydantic.Field(
            alias="makePlusboxVisible",
            description="A hint for frontend to decide whether this plusbox should be visible or not.",
        ),
    ] = None
    """
    A hint for frontend to decide whether this plusbox should be visible or not.
    """

    menu_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="menuUrl"),
        pydantic.Field(
            alias="menuUrl", description="Menu link for the business. Currently only comes from Local attributes."
        ),
    ] = None
    """
    Menu link for the business. Currently only comes from Local attributes.
    """

    page_type_flags: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageTypeFlags"),
        pydantic.Field(alias="pageTypeFlags", description="Type of the web reference."),
    ] = None
    """
    Type of the web reference.
    """

    phone_fprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="phoneFprint"), pydantic.Field(alias="phoneFprint")
    ] = None
    phone_number: typing_extensions.Annotated[
        typing.Optional[TelephoneNumber], FieldMetadata(alias="phoneNumber"), pydantic.Field(alias="phoneNumber")
    ] = None
    postal_address: typing_extensions.Annotated[
        typing.Optional[PostalAddress], FieldMetadata(alias="postalAddress"), pydantic.Field(alias="postalAddress")
    ] = None
    relevance: typing.Optional[float] = pydantic.Field(default=None)
    """
    DEPRECATED / NO LONGER WRITTEN. How relevant the webpage is to the business (clustering distance). Same as LocalListing::Reference.relevance. Typically only set for pages with (page_type_flags & WEB_EXTRACTION && !AUTHORITY).
    """

    show_in_snippets: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="showInSnippets"), pydantic.Field(alias="showInSnippets")
    ] = None
    source: typing.Optional[typing.List[str]] = None
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
