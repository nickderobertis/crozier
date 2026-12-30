

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .travel_flights_airline_config_alliance import TravelFlightsAirlineConfigAlliance
from .travel_flights_airline_config_country_contact_info import TravelFlightsAirlineConfigCountryContactInfo
from .travel_flights_airline_config_green_fares_info import TravelFlightsAirlineConfigGreenFaresInfo
from .travel_flights_airline_config_localized_contact_info import TravelFlightsAirlineConfigLocalizedContactInfo
from .travel_flights_airline_config_type import TravelFlightsAirlineConfigType
from .travel_flights_name_catalog_proto import TravelFlightsNameCatalogProto


class TravelFlightsAirlineConfig(UniversalBaseModel):
    """
    Next ID: 29
    """

    alliance: typing.Optional[TravelFlightsAirlineConfigAlliance] = pydantic.Field(default=None)
    """
    STAR_ALLIANCE
    """

    baggage_carryon_limitations_urls: typing_extensions.Annotated[
        typing.Optional[TravelFlightsNameCatalogProto],
        FieldMetadata(alias="baggageCarryonLimitationsUrls"),
        pydantic.Field(alias="baggageCarryonLimitationsUrls", description="Default url for baggage fee information."),
    ] = None
    """
    Default url for baggage fee information.
    """

    baggage_fee_urls: typing_extensions.Annotated[
        typing.Optional[TravelFlightsNameCatalogProto],
        FieldMetadata(alias="baggageFeeUrls"),
        pydantic.Field(alias="baggageFeeUrls", description="Default url for baggage fee information."),
    ] = None
    """
    Default url for baggage fee information.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode", description="ISO 3166-1 alpha-2 country code in which this airline is domestic."
        ),
    ] = None
    """
    ISO 3166-1 alpha-2 country code in which this airline is domestic.
    """

    country_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[TravelFlightsAirlineConfigCountryContactInfo]],
        FieldMetadata(alias="countryContactInfo"),
        pydantic.Field(
            alias="countryContactInfo",
            description="LocalizedContactInfo allows localization by country and language. Once the data is ready, we will start filling both fields. After that the old field will be deprecated and deleted at some point.",
        ),
    ] = None
    """
    LocalizedContactInfo allows localization by country and language. Once the data is ready, we will start filling both fields. After that the old field will be deprecated and deleted at some point.
    """

    dup_flag: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="dupFlag"),
        pydantic.Field(
            alias="dupFlag",
            description='true, if this carrier\'s IATA code is a "controlled duplicate" (goto/controlled-duplicate).',
        ),
    ] = None
    """
    true, if this carrier's IATA code is a "controlled duplicate" (goto/controlled-duplicate).
    """

    fare_family_urls: typing_extensions.Annotated[
        typing.Optional[TravelFlightsNameCatalogProto],
        FieldMetadata(alias="fareFamilyUrls"),
        pydantic.Field(alias="fareFamilyUrls"),
    ] = None
    fqtv_partner_code: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="fqtvPartnerCode"),
        pydantic.Field(
            alias="fqtvPartnerCode",
            description="IATA codes of airlines who this airline's travel can be credited to for mileage accrual.",
        ),
    ] = None
    """
    IATA codes of airlines who this airline's travel can be credited to for mileage accrual.
    """

    green_fares_info: typing_extensions.Annotated[
        typing.Optional[TravelFlightsAirlineConfigGreenFaresInfo],
        FieldMetadata(alias="greenFaresInfo"),
        pydantic.Field(alias="greenFaresInfo"),
    ] = None
    iata_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iataCode"),
        pydantic.Field(
            alias="iataCode",
            description="Note that some iata_codes are reused (`dup_flag` field). For details, including how to resolve collisions for airlines shown in Google Flights, see: go/controlled-duplicate go/flights-data/airlines#resolving-iata-code-collisions cs/go/controlled-duplicate U2 - some have no IATA code",
        ),
    ] = None
    """
    Note that some iata_codes are reused (`dup_flag` field). For details, including how to resolve collisions for airlines shown in Google Flights, see: go/controlled-duplicate go/flights-data/airlines#resolving-iata-code-collisions cs/go/controlled-duplicate U2 - some have no IATA code
    """

    icao_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="icaoCode"),
        pydantic.Field(alias="icaoCode", description="EZY - some have no ICAO code"),
    ] = None
    """
    EZY - some have no ICAO code
    """

    innovata_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="innovataCode"),
        pydantic.Field(alias="innovataCode", description="U2! - with optional dedup sign ('!')"),
    ] = None
    """
    U2! - with optional dedup sign ('!')
    """

    localized_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[TravelFlightsAirlineConfigLocalizedContactInfo]],
        FieldMetadata(alias="localizedContactInfo"),
        pydantic.Field(alias="localizedContactInfo"),
    ] = None
    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Note: fields #16 and #17 are ununused. The identifier of the airline, e.g. /m/07y2s for United Populated using airlines_mids.csv.
    """

    names: typing.Optional[TravelFlightsNameCatalogProto] = pydantic.Field(default=None)
    """
    EasyJet/イージージェット
    """

    passenger_assistance_urls: typing_extensions.Annotated[
        typing.Optional[TravelFlightsNameCatalogProto],
        FieldMetadata(alias="passengerAssistanceUrls"),
        pydantic.Field(
            alias="passengerAssistanceUrls", description="Default url for passenger assistance information."
        ),
    ] = None
    """
    Default url for passenger assistance information.
    """

    popularity: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of flights with this airline over the next 180 days.
    """

    short_names: typing_extensions.Annotated[
        typing.Optional[TravelFlightsNameCatalogProto],
        FieldMetadata(alias="shortNames"),
        pydantic.Field(alias="shortNames", description="KLM - instead of 'KLM Royal Dutch Airlines'"),
    ] = None
    """
    KLM - instead of 'KLM Royal Dutch Airlines'
    """

    sustainability_program_urls: typing_extensions.Annotated[
        typing.Optional[TravelFlightsNameCatalogProto],
        FieldMetadata(alias="sustainabilityProgramUrls"),
        pydantic.Field(alias="sustainabilityProgramUrls", description="URLs for airlines' sustainability programs."),
    ] = None
    """
    URLs for airlines' sustainability programs.
    """

    type: typing.Optional[TravelFlightsAirlineConfigType] = None
    urls: typing.Optional[TravelFlightsNameCatalogProto] = pydantic.Field(default=None)
    """
    http://www.airfrance.us/
    """

    waiver_summary_urls: typing_extensions.Annotated[
        typing.Optional[TravelFlightsNameCatalogProto],
        FieldMetadata(alias="waiverSummaryUrls"),
        pydantic.Field(alias="waiverSummaryUrls", description="Default url for waiver information."),
    ] = None
    """
    Default url for waiver information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
