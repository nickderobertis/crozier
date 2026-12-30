

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .country_click_distribution import CountryClickDistribution
from .country_country_attachment_document_location_source import CountryCountryAttachmentDocumentLocationSource
from .country_geo_locations import CountryGeoLocations
from .country_metro_nb_feature import CountryMetroNbFeature
from .country_province_geotoken import CountryProvinceGeotoken
from .country_salient_country import CountrySalientCountry
from .quality_salient_countries_salient_country_set import QualitySalientCountriesSalientCountrySet


class CountryCountryAttachment(UniversalBaseModel):
    """
    If you add new fields to this message, do not use any tag value less than the "Next free tag" below. The lower tag values might be missing in this file, but they were used in past for some field, so cannot be used again. Next free tag: 44
    """

    click_distribution: typing_extensions.Annotated[
        typing.Optional[CountryClickDistribution],
        FieldMetadata(alias="clickDistribution"),
        pydantic.Field(
            alias="clickDistribution",
            description="Store weighted click distribution for page level country-id classification.",
        ),
    ] = None
    """
    Store weighted click distribution for page level country-id classification.
    """

    countryid_from_ugc: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="countryidFromUgc"),
        pydantic.Field(
            alias="countryidFromUgc",
            description="Is true if the country attachment was computed through the UGC pipeline.",
        ),
    ] = None
    """
    Is true if the country attachment was computed through the UGC pipeline.
    """

    debug: typing.Optional[str] = pydantic.Field(default=None)
    """
    A non critical field to store debug info for a country attachment. Used in experiments and for debugging.
    """

    debug_source_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="debugSourceUrl"),
        pydantic.Field(
            alias="debugSourceUrl",
            description="Set to the signal source URLs when merging country signals in Alexandria during sitemoves. Essentially if sites A and B move to C, and we merge A and B's signal to C, in the countryattachment signal C will have URL A and B as source_url. Only used for debugging and it doesn't show up in docjoins.",
        ),
    ] = None
    """
    Set to the signal source URLs when merging country signals in Alexandria during sitemoves. Essentially if sites A and B move to C, and we merge A and B's signal to C, in the countryattachment signal C will have URL A and B as source_url. Only used for debugging and it doesn't show up in docjoins.
    """

    document_location_source: typing_extensions.Annotated[
        typing.Optional[CountryCountryAttachmentDocumentLocationSource],
        FieldMetadata(alias="documentLocationSource"),
        pydantic.Field(
            alias="documentLocationSource",
            description="Specifies the origin of `geo_locations`. Right now, it can either come from deprecated Docloc system or the new Brainloc system when Docloc doesn't have sufficient evidence.",
        ),
    ] = None
    """
    Specifies the origin of `geo_locations`. Right now, it can either come from deprecated Docloc system or the new Brainloc system when Docloc doesn't have sufficient evidence.
    """

    exist_next_level: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="existNextLevel"), pydantic.Field(alias="existNextLevel")
    ] = None
    from_language_fallback: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fromLanguageFallback"),
        pydantic.Field(
            alias="fromLanguageFallback",
            description="Booleans to keep track of where the country-id of the page came from. These are used for debugging and/or unittests, and cleared in production.",
        ),
    ] = None
    """
    Booleans to keep track of where the country-id of the page came from. These are used for debugging and/or unittests, and cleared in production.
    """

    from_restricts: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fromRestricts"), pydantic.Field(alias="fromRestricts")
    ] = None
    from_sg_domains: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fromSgDomains"), pydantic.Field(alias="fromSgDomains")
    ] = None
    from_tld: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fromTld"), pydantic.Field(alias="fromTld")
    ] = None
    from_ugc: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fromUgc"), pydantic.Field(alias="fromUgc")
    ] = None
    from_url_pattern: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fromUrlPattern"), pydantic.Field(alias="fromUrlPattern")
    ] = None
    from_wmx: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fromWmx"), pydantic.Field(alias="fromWmx")
    ] = None
    geo_locations: typing_extensions.Annotated[
        typing.Optional[CountryGeoLocations],
        FieldMetadata(alias="geoLocations"),
        pydantic.Field(
            alias="geoLocations",
            description="New MetroID: Now called GeoLocations since the locations could be sublocalities, cities or states. GeoLocations are always more fine grained than country. TODO (jayeshv): Once new MetroID/GeoLocations is launched everywhere, deleted old MetroID related fields.",
        ),
    ] = None
    """
    New MetroID: Now called GeoLocations since the locations could be sublocalities, cities or states. GeoLocations are always more fine grained than country. TODO (jayeshv): Once new MetroID/GeoLocations is launched everywhere, deleted old MetroID related fields.
    """

    global_: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="global"), pydantic.Field(alias="global")
    ] = None
    is_valid_for_country_restrict: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isValidForCountryRestrict"),
        pydantic.Field(
            alias="isValidForCountryRestrict",
            description="Set to true if the local_countries field can be used for country restricts as well.",
        ),
    ] = None
    """
    Set to true if the local_countries field can be used for country restricts as well.
    """

    local_countries: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="localCountries"),
        pydantic.Field(
            alias="localCountries", description="two-letter(lower-case) countrycode, e.g. us countries that is local to"
        ),
    ] = None
    """
    two-letter(lower-case) countrycode, e.g. us countries that is local to
    """

    local_country_codes: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="localCountryCodes"),
        pydantic.Field(
            alias="localCountryCodes",
            description="Fields that actually store the country id in docjoins. The format of this data is defined in //i18n/identifiers/stableinternalregionconverter.cc. Converter defined there can be used to convert it to RegionCode format.",
        ),
    ] = None
    """
    Fields that actually store the country id in docjoins. The format of this data is defined in //i18n/identifiers/stableinternalregionconverter.cc. Converter defined there can be used to convert it to RegionCode format.
    """

    metro_id_list: typing_extensions.Annotated[
        typing.Optional[typing.List[CountryMetroNbFeature]],
        FieldMetadata(alias="metroIdList"),
        pydantic.Field(
            alias="metroIdList",
            description="Metro locations: list of NavBoost feature V2 associated with a doc, along with the enclosing province. Metro locations with new tags.",
        ),
    ] = None
    """
    Metro locations: list of NavBoost feature V2 associated with a doc, along with the enclosing province. Metro locations with new tags.
    """

    metro_location_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="metroLocationId"),
        pydantic.Field(
            alias="metroLocationId",
            description="Metro level data. metro_location_id stores geotokens for metro restricts.",
        ),
    ] = None
    """
    Metro level data. metro_location_id stores geotokens for metro restricts.
    """

    metro_navboost: typing_extensions.Annotated[
        typing.Optional[typing.List[CountryMetroNbFeature]],
        FieldMetadata(alias="metroNavboost"),
        pydantic.Field(
            alias="metroNavboost", description="Metro navboost: list of (NavBoost feature V2, navboost float) pairs."
        ),
    ] = None
    """
    Metro navboost: list of (NavBoost feature V2, navboost float) pairs.
    """

    province_geotoken_list: typing_extensions.Annotated[
        typing.Optional[typing.List[CountryProvinceGeotoken]],
        FieldMetadata(alias="provinceGeotokenList"),
        pydantic.Field(alias="provinceGeotokenList"),
    ] = None
    related_countries: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="relatedCountries"),
        pydantic.Field(
            alias="relatedCountries",
            description="two-letter(lower-case) countrycode, e.g. us countries that is related to, but not local to",
        ),
    ] = None
    """
    two-letter(lower-case) countrycode, e.g. us countries that is related to, but not local to
    """

    related_country_codes: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="relatedCountryCodes"),
        pydantic.Field(alias="relatedCountryCodes"),
    ] = None
    restrict_countries: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="restrictCountries"),
        pydantic.Field(
            alias="restrictCountries",
            description="List of two-letter(lower-case) countrycodes(e.g. us) valid for restricts. Typically cloned out of local_countries if is_valid_for_country_restrict is set to true.",
        ),
    ] = None
    """
    List of two-letter(lower-case) countrycodes(e.g. us) valid for restricts. Typically cloned out of local_countries if is_valid_for_country_restrict is set to true.
    """

    salient_countries: typing_extensions.Annotated[
        typing.Optional[typing.List[CountrySalientCountry]],
        FieldMetadata(alias="salientCountries"),
        pydantic.Field(
            alias="salientCountries",
            description="[Experimental]: Top salient countries for a doc. If a country can not be found on this field it can be considered that this doc is not relevant to it.",
        ),
    ] = None
    """
    [Experimental]: Top salient countries for a doc. If a country can not be found on this field it can be considered that this doc is not relevant to it.
    """

    salient_country_set: typing_extensions.Annotated[
        typing.Optional[QualitySalientCountriesSalientCountrySet],
        FieldMetadata(alias="salientCountrySet"),
        pydantic.Field(alias="salientCountrySet"),
    ] = None
    sitename: typing.Optional[str] = pydantic.Field(default=None)
    """
    Domain name of keys in filtering metro reducer class, used only by the intermediate mapreduces to produce filtered data.
    """

    super_global: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="superGlobal"),
        pydantic.Field(
            alias="superGlobal",
            description="Super global pages get lesser demotion than global pages. A document can only be either global or super_global but not both.",
        ),
    ] = None
    """
    Super global pages get lesser demotion than global pages. A document can only be either global or super_global but not both.
    """

    url_pattern_based_country: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="urlPatternBasedCountry"),
        pydantic.Field(alias="urlPatternBasedCountry"),
    ] = None
    url_pattern_based_language: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="urlPatternBasedLanguage"),
        pydantic.Field(
            alias="urlPatternBasedLanguage", description="Language and country extracted using the URL pattern map."
        ),
    ] = None
    """
    Language and country extracted using the URL pattern map.
    """

    user_visible_country_from_logs: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userVisibleCountryFromLogs"),
        pydantic.Field(
            alias="userVisibleCountryFromLogs",
            description="This is used to store the visible country id computed from logs data",
        ),
    ] = None
    """
    This is used to store the visible country id computed from logs data
    """

    user_visible_local_country: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="userVisibleLocalCountry"),
        pydantic.Field(
            alias="userVisibleLocalCountry",
            description="This is the country id we show to users on the result page. This is kept different from country demotion country id because we dont want to expose our backoff and url based detection algorithm - also we want to be ultra conservative in showing this.",
        ),
    ] = None
    """
    This is the country id we show to users on the result page. This is kept different from country demotion country id because we dont want to expose our backoff and url based detection algorithm - also we want to be ultra conservative in showing this.
    """

    weight_above_ideal_for_localness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="weightAboveIdealForLocalness"),
        pydantic.Field(
            alias="weightAboveIdealForLocalness",
            description="If result is global, store weight above ideal, as a confidence signal. Used in query localness, cleared in production CountryAttachment.",
        ),
    ] = None
    """
    If result is global, store weight above ideal, as a confidence signal. Used in query localness, cleared in production CountryAttachment.
    """

    wmx_country: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="wmxCountry"),
        pydantic.Field(alias="wmxCountry", description="Country specified for a web-site through webmaster console."),
    ] = None
    """
    Country specified for a web-site through webmaster console.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
