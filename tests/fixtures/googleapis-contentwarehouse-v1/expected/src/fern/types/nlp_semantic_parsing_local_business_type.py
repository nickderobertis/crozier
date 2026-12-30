

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_business_type_vehicle_type_item import (
    NlpSemanticParsingLocalBusinessTypeVehicleTypeItem,
)


class NlpSemanticParsingLocalBusinessType(UniversalBaseModel):
    """
    A high-level categorization of business types. Used for location elements that are either BUSINESS_NAME or BUSINESS_CATEGORY. The business types roughly correspond to QRef collections and should be interpreted broadly. E.g., hotel also include motels, youth hostels, and guest houses; restaurants includes bars and cafes, etc. Business types can be populated by QRef collections; other population is done by grammar categories from local_categories.grammar. It is expected that some business organizations will match more than one business type. E.g., Safeway is both a grocery store and a pharmacy. Next ID: 43 NOTE(oksana): LocalCategoryReliable grammar over-rides a few business type queries to include hyper_reliable location element. If you change this, please make sure that LocalCategoryReliable grammar reflects this too. LINT.IfChange
    """

    airline: typing.Optional[bool] = None
    airport: typing.Optional[bool] = None
    bank: typing.Optional[bool] = None
    bike_sharing_station: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="bikeSharingStation"), pydantic.Field(alias="bikeSharingStation")
    ] = None
    bus_stop: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="busStop"), pydantic.Field(alias="busStop")
    ] = None
    clothing_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="clothingStore"), pydantic.Field(alias="clothingStore")
    ] = None
    cuisine_gcid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="cuisineGcid"),
        pydantic.Field(
            alias="cuisineGcid",
            description='If the element implies a cuisine type then we include the gcid string when available. Currently this happens for BUSINESS_CATEGORY type. The field is repeated to model categories like "mandarin buffet restaurant" with multiple cuisine gcid\'s: mandarin_restaurant and buffet_restaurant.',
        ),
    ] = None
    """
    If the element implies a cuisine type then we include the gcid string when available. Currently this happens for BUSINESS_CATEGORY type. The field is repeated to model categories like "mandarin buffet restaurant" with multiple cuisine gcid's: mandarin_restaurant and buffet_restaurant.
    """

    department_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="departmentStore"), pydantic.Field(alias="departmentStore")
    ] = None
    drug_drop_off: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="drugDropOff"), pydantic.Field(alias="drugDropOff")
    ] = None
    electric_vehicle_charging_station: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="electricVehicleChargingStation"),
        pydantic.Field(alias="electricVehicleChargingStation"),
    ] = None
    electronic_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="electronicStore"), pydantic.Field(alias="electronicStore")
    ] = None
    emergency: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field is used to determine the emergency type of the element, which is specified by the grammar parse in (http://cs/file:googledata/localsearch/quality/grammar/local_patterns.asciipb). e.g. "coronavirus_treatment_locations" TODO(b/151330576) Deprecate the emergency field and replace with normal triggering.
    """

    food_pantry: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="foodPantry"), pydantic.Field(alias="foodPantry")
    ] = None
    gas_station: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="gasStation"), pydantic.Field(alias="gasStation")
    ] = None
    grocery_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="groceryStore"), pydantic.Field(alias="groceryStore")
    ] = None
    hairdresser: typing.Optional[bool] = None
    hardware_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hardwareStore"), pydantic.Field(alias="hardwareStore")
    ] = None
    hospital: typing.Optional[bool] = None
    hotel: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Also youth hostels, guest houses, etc.
    """

    parking: typing.Optional[bool] = None
    pet_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="petStore"), pydantic.Field(alias="petStore")
    ] = None
    pharmacy: typing.Optional[bool] = None
    qref_transit_station: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="qrefTransitStation"),
        pydantic.Field(
            alias="qrefTransitStation",
            description='This is used for transit stations annotated by QRef. The transit_station business_type above is only used for business categories, and therefore is used downstream to find nearby stations rather than a particular station, and so cannot be present in a Location that is a specific station from QRef. For these cases, this business_type is used instead. e.g. "grand central" "millbrae station" "union station" will have business_type qref_transit_station',
        ),
    ] = None
    """
    This is used for transit stations annotated by QRef. The transit_station business_type above is only used for business categories, and therefore is used downstream to find nearby stations rather than a particular station, and so cannot be present in a Location that is a specific station from QRef. For these cases, this business_type is used instead. e.g. "grand central" "millbrae station" "union station" will have business_type qref_transit_station
    """

    restaurant: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Also bars and cafes
    """

    retail: typing.Optional[bool] = None
    school: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Pre-k to high school
    """

    shopping_center: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="shoppingCenter"), pydantic.Field(alias="shoppingCenter")
    ] = None
    soup_kitchen: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="soupKitchen"), pydantic.Field(alias="soupKitchen")
    ] = None
    sport_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sportStore"), pydantic.Field(alias="sportStore")
    ] = None
    subway_station: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="subwayStation"), pydantic.Field(alias="subwayStation")
    ] = None
    telecom: typing.Optional[bool] = None
    toy_store: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="toyStore"), pydantic.Field(alias="toyStore")
    ] = None
    train_station: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="trainStation"), pydantic.Field(alias="trainStation")
    ] = None
    transit_line: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="transitLine"),
        pydantic.Field(
            alias="transitLine",
            description='A particular line in a transit system, e.g., "3 train", "Red Line", "Cirle Line", etc.',
        ),
    ] = None
    """
    A particular line in a transit system, e.g., "3 train", "Red Line", "Cirle Line", etc.
    """

    transit_operator: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="transitOperator"),
        pydantic.Field(
            alias="transitOperator", description='Operator of a transit line, e.g., "MTA", "BART", "CTA", etc.'
        ),
    ] = None
    """
    Operator of a transit line, e.g., "MTA", "BART", "CTA", etc.
    """

    transit_station: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="transitStation"),
        pydantic.Field(
            alias="transitStation",
            description="The different types of transit station business types will be used to figure out which vehicle types to use when querying Tripfinder's SearchStations service. The stations in that backend seem to be divided into HEAVY_RAIL, SUBWAY, and TRAM. There isn't a very reliable division between intercity rail and commuter rail -- Amtrak, LIRR, PATH, and NJ Transit are all classified as HEAVY_RAIL. That's why in these types we make a distinction between train and subway, and not train and muni_rail, (unlike TransitMode in the TravelAction proto).",
        ),
    ] = None
    """
    The different types of transit station business types will be used to figure out which vehicle types to use when querying Tripfinder's SearchStations service. The stations in that backend seem to be divided into HEAVY_RAIL, SUBWAY, and TRAM. There isn't a very reliable division between intercity rail and commuter rail -- Amtrak, LIRR, PATH, and NJ Transit are all classified as HEAVY_RAIL. That's why in these types we make a distinction between train and subway, and not train and muni_rail, (unlike TransitMode in the TravelAction proto).
    """

    university: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Also colleges
    """

    vehicle_type: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingLocalBusinessTypeVehicleTypeItem]],
        FieldMetadata(alias="vehicleType"),
        pydantic.Field(
            alias="vehicleType",
            description='All of the vehicle types serviced by this business or business category. e.g. VEHICLE_TYPE_RAIL and VEHICLE_TYPE__BUS for "transit stop". This allows downstream to serve different result types for transit station categories in different languages. e.g. In en-US "train station" seeks both railway station and subway station results. But the equivalent word in French/Italian/German seeks only railway stations.',
        ),
    ] = None
    """
    All of the vehicle types serviced by this business or business category. e.g. VEHICLE_TYPE_RAIL and VEHICLE_TYPE__BUS for "transit stop". This allows downstream to serve different result types for transit station categories in different languages. e.g. In en-US "train station" seeks both railway station and subway station results. But the equivalent word in French/Italian/German seeks only railway stations.
    """

    venue: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Stadiums, theaters, cinemas, etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
