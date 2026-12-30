

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_name_proto import GeostoreNameProto
from .geostore_point_proto import GeostorePointProto
from .geostore_rect_proto import GeostoreRectProto
from .repository_webref_geo_metadata_proto_address_synonym import RepositoryWebrefGeoMetadataProtoAddressSynonym
from .repository_webref_wikipedia_geocode import RepositoryWebrefWikipediaGeocode


class RepositoryWebrefGeoMetadataProto(UniversalBaseModel):
    """
    Geo-specific information about the entity. Next available tag: 34.
    """

    address: typing.Optional["GeostoreAddressProto"] = pydantic.Field(default=None)
    """
    Stores parent/container information containing city, province & country.
    """

    address_synonyms: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefGeoMetadataProtoAddressSynonym]],
        FieldMetadata(alias="addressSynonyms"),
        pydantic.Field(
            alias="addressSynonyms",
            description="This field is only provided through the online qref interface (QrefMetadata). This is a fairly simple extraction from the /geo/type/feature/address_proto_blob triple.",
        ),
    ] = None
    """
    This field is only provided through the online qref interface (QrefMetadata). This is a fairly simple extraction from the /geo/type/feature/address_proto_blob triple.
    """

    area_km2: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="areaKm2"),
        pydantic.Field(
            alias="areaKm2",
            description="Area in km^2 of the feature if the feature has polygon. Only set by qrefmetadata.",
        ),
    ] = None
    """
    Area in km^2 of the feature if the feature has polygon. Only set by qrefmetadata.
    """

    bound: typing.Optional[GeostoreRectProto] = pydantic.Field(default=None)
    """
    The tight bounds of this feature. Note that these are different from the FeatureProto.bound field.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode",
            description="Country code of the country of the entity. Only available in qref-metadata.",
        ),
    ] = None
    """
    Country code of the country of the entity. Only available in qref-metadata.
    """

    location: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    The geographic location (center) and geometry of this entity. See geostore.FeatureProto for more details.
    """

    name: typing.Optional[GeostoreNameProto] = pydantic.Field(default=None)
    """
    The best name from Oyster for this entity. Is only included for some types of entities, and is a trimmed version of the proto (some fields are cleared).
    """

    oyster_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="oysterId"),
        pydantic.Field(alias="oysterId", description="The oyster id of the entity"),
    ] = None
    """
    The oyster id of the entity
    """

    stable_integer_country_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="stableIntegerCountryCode"),
        pydantic.Field(
            alias="stableIntegerCountryCode",
            description="Numerical country code, converted with i18n/identifiers/stableinternalregionconverter.h. It is the same as country_code, but it is available in the annotator model (and takes less space).",
        ),
    ] = None
    """
    Numerical country code, converted with i18n/identifiers/stableinternalregionconverter.h. It is the same as country_code, but it is available in the annotator model (and takes less space).
    """

    timezone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Timezone if the feature is contained inside one.
    """

    wp_location: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefWikipediaGeocode]],
        FieldMetadata(alias="wpLocation"),
        pydantic.Field(
            alias="wpLocation",
            description="Information about the geographic location (center) extracted from the wikijoins.",
        ),
    ] = None
    """
    Information about the geographic location (center) extracted from the wikijoins.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .geostore_address_proto import GeostoreAddressProto

update_forward_refs(RepositoryWebrefGeoMetadataProto, GeostoreAddressProto=GeostoreAddressProto)
