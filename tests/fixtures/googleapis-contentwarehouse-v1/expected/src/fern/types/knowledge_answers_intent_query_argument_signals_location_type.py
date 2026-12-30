

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryArgumentSignalsLocationType(enum.StrEnum):
    """
    The type category for the location stored in this Argument, if it exists.
    """

    TYPE_ANY = "TYPE_ANY"
    TYPE_TRANSPORTATION = "TYPE_TRANSPORTATION"
    TYPE_ROUTE = "TYPE_ROUTE"
    TYPE_DEPRECATED_HIGHWAY_DO_NOT_USE = "TYPE_DEPRECATED_HIGHWAY_DO_NOT_USE"
    TYPE_HIGHWAY = "TYPE_HIGHWAY"
    TYPE_HIGHWAY1 = "TYPE_HIGHWAY_1"
    TYPE_HIGHWAY2 = "TYPE_HIGHWAY_2"
    TYPE_HIGHWAY3 = "TYPE_HIGHWAY_3"
    TYPE_HIGHWAY4 = "TYPE_HIGHWAY_4"
    TYPE_HIGHWAY5 = "TYPE_HIGHWAY_5"
    TYPE_HIGHWAY6 = "TYPE_HIGHWAY_6"
    TYPE_HIGHWAY7 = "TYPE_HIGHWAY_7"
    TYPE_HIGHWAY8 = "TYPE_HIGHWAY_8"
    TYPE_HIGHWAY9 = "TYPE_HIGHWAY_9"
    TYPE_BICYCLE_ROUTE = "TYPE_BICYCLE_ROUTE"
    TYPE_TRAIL = "TYPE_TRAIL"
    TYPE_SEGMENT = "TYPE_SEGMENT"
    TYPE_ROAD = "TYPE_ROAD"
    TYPE_RAILWAY = "TYPE_RAILWAY"
    TYPE_STANDARD_TRACK = "TYPE_STANDARD_TRACK"
    TYPE_JR_TRACK = "TYPE_JR_TRACK"
    TYPE_NARROW_TRACK = "TYPE_NARROW_TRACK"
    TYPE_MONORAIL_TRACK = "TYPE_MONORAIL_TRACK"
    TYPE_SUBWAY_TRACK = "TYPE_SUBWAY_TRACK"
    TYPE_LIGHT_RAIL_TRACK = "TYPE_LIGHT_RAIL_TRACK"
    TYPE_BROAD_TRACK = "TYPE_BROAD_TRACK"
    TYPE_HIGH_SPEED_RAIL = "TYPE_HIGH_SPEED_RAIL"
    TYPE_TROLLEY_TRACK = "TYPE_TROLLEY_TRACK"
    TYPE_FERRY = "TYPE_FERRY"
    TYPE_FERRY_BOAT = "TYPE_FERRY_BOAT"
    TYPE_FERRY_TRAIN = "TYPE_FERRY_TRAIN"
    TYPE_VIRTUAL_SEGMENT = "TYPE_VIRTUAL_SEGMENT"
    TYPE_INTERSECTION = "TYPE_INTERSECTION"
    TYPE_TRANSIT = "TYPE_TRANSIT"
    TYPE_TRANSIT_STATION = "TYPE_TRANSIT_STATION"
    TYPE_BUS_STATION = "TYPE_BUS_STATION"
    TYPE_TRAMWAY_STATION = "TYPE_TRAMWAY_STATION"
    TYPE_TRAIN_STATION = "TYPE_TRAIN_STATION"
    TYPE_SUBWAY_STATION = "TYPE_SUBWAY_STATION"
    TYPE_FERRY_TERMINAL = "TYPE_FERRY_TERMINAL"
    TYPE_AIRPORT = "TYPE_AIRPORT"
    TYPE_AIRPORT_CIVIL = "TYPE_AIRPORT_CIVIL"
    TYPE_AIRPORT_MILITARY = "TYPE_AIRPORT_MILITARY"
    TYPE_AIRPORT_MIXED = "TYPE_AIRPORT_MIXED"
    TYPE_HELIPORT = "TYPE_HELIPORT"
    TYPE_SEAPLANE_BASE = "TYPE_SEAPLANE_BASE"
    TYPE_AIRSTRIP = "TYPE_AIRSTRIP"
    TYPE_CABLE_CAR_STATION = "TYPE_CABLE_CAR_STATION"
    TYPE_GONDOLA_LIFT_STATION = "TYPE_GONDOLA_LIFT_STATION"
    TYPE_FUNICULAR_STATION = "TYPE_FUNICULAR_STATION"
    TYPE_SPECIAL_STATION = "TYPE_SPECIAL_STATION"
    TYPE_HORSE_CARRIAGE_STATION = "TYPE_HORSE_CARRIAGE_STATION"
    TYPE_MONORAIL_STATION = "TYPE_MONORAIL_STATION"
    TYPE_SEAPORT = "TYPE_SEAPORT"
    TYPE_TRANSIT_STOP = "TYPE_TRANSIT_STOP"
    TYPE_TRANSIT_TRIP = "TYPE_TRANSIT_TRIP"
    TYPE_TRANSIT_DEPARTURE = "TYPE_TRANSIT_DEPARTURE"
    TYPE_TRANSIT_LEG = "TYPE_TRANSIT_LEG"
    TYPE_TRANSIT_LINE = "TYPE_TRANSIT_LINE"
    TYPE_TRANSIT_AGENCY_DEPRECATED_VALUE = "TYPE_TRANSIT_AGENCY_DEPRECATED_VALUE"
    TYPE_TRANSIT_TRANSFER = "TYPE_TRANSIT_TRANSFER"
    TYPE_SEGMENT_PATH = "TYPE_SEGMENT_PATH"
    TYPE_ROAD_SIGN = "TYPE_ROAD_SIGN"
    TYPE_INTERSECTION_GROUP = "TYPE_INTERSECTION_GROUP"
    TYPE_PATHWAY = "TYPE_PATHWAY"
    TYPE_RESTRICTION_GROUP = "TYPE_RESTRICTION_GROUP"
    TYPE_TOLL_CLUSTER = "TYPE_TOLL_CLUSTER"
    TYPE_POLITICAL = "TYPE_POLITICAL"
    TYPE_COUNTRY = "TYPE_COUNTRY"
    TYPE_ADMINISTRATIVE_AREA = "TYPE_ADMINISTRATIVE_AREA"
    TYPE_ADMINISTRATIVE_AREA1 = "TYPE_ADMINISTRATIVE_AREA1"
    TYPE_US_STATE = "TYPE_US_STATE"
    TYPE_GB_COUNTRY = "TYPE_GB_COUNTRY"
    TYPE_JP_TODOUFUKEN = "TYPE_JP_TODOUFUKEN"
    TYPE_ADMINISTRATIVE_AREA2 = "TYPE_ADMINISTRATIVE_AREA2"
    TYPE_GB_FORMER_POSTAL_COUNTY = "TYPE_GB_FORMER_POSTAL_COUNTY"
    TYPE_GB_TRADITIONAL_COUNTY = "TYPE_GB_TRADITIONAL_COUNTY"
    TYPE_ADMINISTRATIVE_AREA3 = "TYPE_ADMINISTRATIVE_AREA3"
    TYPE_ADMINISTRATIVE_AREA4 = "TYPE_ADMINISTRATIVE_AREA4"
    TYPE_ADMINISTRATIVE_AREA5 = "TYPE_ADMINISTRATIVE_AREA5"
    TYPE_ADMINISTRATIVE_AREA6 = "TYPE_ADMINISTRATIVE_AREA6"
    TYPE_ADMINISTRATIVE_AREA7 = "TYPE_ADMINISTRATIVE_AREA7"
    TYPE_ADMINISTRATIVE_AREA8 = "TYPE_ADMINISTRATIVE_AREA8"
    TYPE_ADMINISTRATIVE_AREA9 = "TYPE_ADMINISTRATIVE_AREA9"
    TYPE_COLLOQUIAL_AREA = "TYPE_COLLOQUIAL_AREA"
    TYPE_RESERVATION = "TYPE_RESERVATION"
    TYPE_LOCALITY = "TYPE_LOCALITY"
    TYPE_GB_POST_TOWN = "TYPE_GB_POST_TOWN"
    TYPE_JP_GUN = "TYPE_JP_GUN"
    TYPE_JP_SHIKUCHOUSON = "TYPE_JP_SHIKUCHOUSON"
    TYPE_JP_SUB_SHIKUCHOUSON = "TYPE_JP_SUB_SHIKUCHOUSON"
    TYPE_COLLOQUIAL_CITY = "TYPE_COLLOQUIAL_CITY"
    TYPE_SUBLOCALITY = "TYPE_SUBLOCALITY"
    TYPE_US_BOROUGH = "TYPE_US_BOROUGH"
    TYPE_GB_DEPENDENT_LOCALITY = "TYPE_GB_DEPENDENT_LOCALITY"
    TYPE_JP_OOAZA = "TYPE_JP_OOAZA"
    TYPE_JP_KOAZA = "TYPE_JP_KOAZA"
    TYPE_JP_GAIKU = "TYPE_JP_GAIKU"
    TYPE_GB_DOUBLE_DEPENDENT_LOCALITY = "TYPE_GB_DOUBLE_DEPENDENT_LOCALITY"
    TYPE_JP_CHIBAN = "TYPE_JP_CHIBAN"
    TYPE_JP_EDABAN = "TYPE_JP_EDABAN"
    TYPE_SUBLOCALITY1 = "TYPE_SUBLOCALITY1"
    TYPE_SUBLOCALITY2 = "TYPE_SUBLOCALITY2"
    TYPE_SUBLOCALITY3 = "TYPE_SUBLOCALITY3"
    TYPE_SUBLOCALITY4 = "TYPE_SUBLOCALITY4"
    TYPE_SUBLOCALITY5 = "TYPE_SUBLOCALITY5"
    TYPE_NEIGHBORHOOD = "TYPE_NEIGHBORHOOD"
    TYPE_CONSTITUENCY = "TYPE_CONSTITUENCY"
    TYPE_DESIGNATED_MARKET_AREA = "TYPE_DESIGNATED_MARKET_AREA"
    TYPE_SCHOOL_DISTRICT = "TYPE_SCHOOL_DISTRICT"
    TYPE_LAND_PARCEL = "TYPE_LAND_PARCEL"
    TYPE_DISPUTED_AREA = "TYPE_DISPUTED_AREA"
    TYPE_POLICE_JURISDICTION = "TYPE_POLICE_JURISDICTION"
    TYPE_STATISTICAL_AREA = "TYPE_STATISTICAL_AREA"
    TYPE_CONSTITUENCY_FUTURE = "TYPE_CONSTITUENCY_FUTURE"
    TYPE_PARK = "TYPE_PARK"
    TYPE_GOLF_COURSE = "TYPE_GOLF_COURSE"
    TYPE_LOCAL_PARK = "TYPE_LOCAL_PARK"
    TYPE_NATIONAL_PARK = "TYPE_NATIONAL_PARK"
    TYPE_US_NATIONAL_PARK = "TYPE_US_NATIONAL_PARK"
    TYPE_US_NATIONAL_MONUMENT = "TYPE_US_NATIONAL_MONUMENT"
    TYPE_NATIONAL_FOREST = "TYPE_NATIONAL_FOREST"
    TYPE_PROVINCIAL_PARK = "TYPE_PROVINCIAL_PARK"
    TYPE_PROVINCIAL_FOREST = "TYPE_PROVINCIAL_FOREST"
    TYPE_CAMPGROUNDS = "TYPE_CAMPGROUNDS"
    TYPE_HIKING_AREA = "TYPE_HIKING_AREA"
    TYPE_BUSINESS = "TYPE_BUSINESS"
    TYPE_GOVERNMENT = "TYPE_GOVERNMENT"
    TYPE_BORDER_CROSSING = "TYPE_BORDER_CROSSING"
    TYPE_CITY_HALL = "TYPE_CITY_HALL"
    TYPE_COURTHOUSE = "TYPE_COURTHOUSE"
    TYPE_EMBASSY = "TYPE_EMBASSY"
    TYPE_LIBRARY = "TYPE_LIBRARY"
    TYPE_SCHOOL = "TYPE_SCHOOL"
    TYPE_UNIVERSITY = "TYPE_UNIVERSITY"
    TYPE_EMERGENCY = "TYPE_EMERGENCY"
    TYPE_HOSPITAL = "TYPE_HOSPITAL"
    TYPE_PHARMACY = "TYPE_PHARMACY"
    TYPE_POLICE = "TYPE_POLICE"
    TYPE_FIRE = "TYPE_FIRE"
    TYPE_DOCTOR = "TYPE_DOCTOR"
    TYPE_DENTIST = "TYPE_DENTIST"
    TYPE_VETERINARIAN = "TYPE_VETERINARIAN"
    TYPE_TRAVEL_SERVICE = "TYPE_TRAVEL_SERVICE"
    TYPE_LODGING = "TYPE_LODGING"
    TYPE_RESTAURANT = "TYPE_RESTAURANT"
    TYPE_GAS_STATION = "TYPE_GAS_STATION"
    TYPE_PARKING = "TYPE_PARKING"
    TYPE_POST_OFFICE = "TYPE_POST_OFFICE"
    TYPE_REST_AREA = "TYPE_REST_AREA"
    TYPE_CASH_MACHINE = "TYPE_CASH_MACHINE"
    TYPE_CAR_RENTAL = "TYPE_CAR_RENTAL"
    TYPE_CAR_REPAIR = "TYPE_CAR_REPAIR"
    TYPE_SHOPPING = "TYPE_SHOPPING"
    TYPE_GROCERY = "TYPE_GROCERY"
    TYPE_TOURIST_DESTINATION = "TYPE_TOURIST_DESTINATION"
    TYPE_ECO_TOURIST_DESTINATION = "TYPE_ECO_TOURIST_DESTINATION"
    TYPE_BIRD_WATCHING = "TYPE_BIRD_WATCHING"
    TYPE_FISHING = "TYPE_FISHING"
    TYPE_HUNTING = "TYPE_HUNTING"
    TYPE_NATURE_RESERVE = "TYPE_NATURE_RESERVE"
    TYPE_TEMPLE = "TYPE_TEMPLE"
    TYPE_CHURCH = "TYPE_CHURCH"
    TYPE_GURUDWARA = "TYPE_GURUDWARA"
    TYPE_HINDU_TEMPLE = "TYPE_HINDU_TEMPLE"
    TYPE_MOSQUE = "TYPE_MOSQUE"
    TYPE_SYNAGOGUE = "TYPE_SYNAGOGUE"
    TYPE_STADIUM = "TYPE_STADIUM"
    TYPE_BAR = "TYPE_BAR"
    TYPE_MOVIE_RENTAL = "TYPE_MOVIE_RENTAL"
    TYPE_COFFEE = "TYPE_COFFEE"
    TYPE_GOLF = "TYPE_GOLF"
    TYPE_BANK = "TYPE_BANK"
    TYPE_DOODLE = "TYPE_DOODLE"
    TYPE_GROUNDS = "TYPE_GROUNDS"
    TYPE_AIRPORT_GROUNDS = "TYPE_AIRPORT_GROUNDS"
    TYPE_BUILDING_GROUNDS = "TYPE_BUILDING_GROUNDS"
    TYPE_CEMETERY = "TYPE_CEMETERY"
    TYPE_HOSPITAL_GROUNDS = "TYPE_HOSPITAL_GROUNDS"
    TYPE_INDUSTRIAL = "TYPE_INDUSTRIAL"
    TYPE_MILITARY = "TYPE_MILITARY"
    TYPE_SHOPPING_CENTER = "TYPE_SHOPPING_CENTER"
    TYPE_SPORTS_COMPLEX = "TYPE_SPORTS_COMPLEX"
    TYPE_UNIVERSITY_GROUNDS = "TYPE_UNIVERSITY_GROUNDS"
    TYPE_DEPRECATED_TARMAC = "TYPE_DEPRECATED_TARMAC"
    TYPE_ENCLOSED_TRAFFIC_AREA = "TYPE_ENCLOSED_TRAFFIC_AREA"
    TYPE_PARKING_LOT = "TYPE_PARKING_LOT"
    TYPE_PARKING_GARAGE = "TYPE_PARKING_GARAGE"
    TYPE_OFF_ROAD_AREA = "TYPE_OFF_ROAD_AREA"
    TYPE_BORDER = "TYPE_BORDER"
    TYPE_BUILDING = "TYPE_BUILDING"
    TYPE_GEOCODED_ADDRESS = "TYPE_GEOCODED_ADDRESS"
    TYPE_NATURAL_FEATURE = "TYPE_NATURAL_FEATURE"
    TYPE_TERRAIN = "TYPE_TERRAIN"
    TYPE_SAND = "TYPE_SAND"
    TYPE_BEACH = "TYPE_BEACH"
    TYPE_DUNE = "TYPE_DUNE"
    TYPE_ROCKY = "TYPE_ROCKY"
    TYPE_ICE = "TYPE_ICE"
    TYPE_GLACIER = "TYPE_GLACIER"
    TYPE_BUILT_UP_AREA = "TYPE_BUILT_UP_AREA"
    TYPE_VEGETATION = "TYPE_VEGETATION"
    TYPE_SHRUBBERY = "TYPE_SHRUBBERY"
    TYPE_WOODS = "TYPE_WOODS"
    TYPE_AGRICULTURAL = "TYPE_AGRICULTURAL"
    TYPE_GRASSLAND = "TYPE_GRASSLAND"
    TYPE_TUNDRA = "TYPE_TUNDRA"
    TYPE_DESERT = "TYPE_DESERT"
    TYPE_SALT_FLAT = "TYPE_SALT_FLAT"
    TYPE_WATER = "TYPE_WATER"
    TYPE_OCEAN = "TYPE_OCEAN"
    TYPE_BAY = "TYPE_BAY"
    TYPE_BIGHT = "TYPE_BIGHT"
    TYPE_LAGOON = "TYPE_LAGOON"
    TYPE_SEA = "TYPE_SEA"
    TYPE_STRAIT = "TYPE_STRAIT"
    TYPE_INLET = "TYPE_INLET"
    TYPE_FJORD = "TYPE_FJORD"
    TYPE_LAKE = "TYPE_LAKE"
    TYPE_SEASONAL_LAKE = "TYPE_SEASONAL_LAKE"
    TYPE_RESERVOIR = "TYPE_RESERVOIR"
    TYPE_POND = "TYPE_POND"
    TYPE_RIVER = "TYPE_RIVER"
    TYPE_RAPIDS = "TYPE_RAPIDS"
    TYPE_DISTRIBUTARY = "TYPE_DISTRIBUTARY"
    TYPE_CONFLUENCE = "TYPE_CONFLUENCE"
    TYPE_WATERFALL = "TYPE_WATERFALL"
    TYPE_SPRING = "TYPE_SPRING"
    TYPE_GEYSER = "TYPE_GEYSER"
    TYPE_HOT_SPRING = "TYPE_HOT_SPRING"
    TYPE_SEASONAL_RIVER = "TYPE_SEASONAL_RIVER"
    TYPE_WADI = "TYPE_WADI"
    TYPE_ESTUARY = "TYPE_ESTUARY"
    TYPE_WETLAND = "TYPE_WETLAND"
    TYPE_WATER_NAVIGATION = "TYPE_WATER_NAVIGATION"
    TYPE_FORD = "TYPE_FORD"
    TYPE_CANAL = "TYPE_CANAL"
    TYPE_HARBOR = "TYPE_HARBOR"
    TYPE_CHANNEL = "TYPE_CHANNEL"
    TYPE_REEF = "TYPE_REEF"
    TYPE_REEF_FLAT = "TYPE_REEF_FLAT"
    TYPE_REEF_GROWTH = "TYPE_REEF_GROWTH"
    TYPE_REEF_EXTENT = "TYPE_REEF_EXTENT"
    TYPE_REEF_ROCK_SUBMERGED = "TYPE_REEF_ROCK_SUBMERGED"
    TYPE_IRRIGATION = "TYPE_IRRIGATION"
    TYPE_DAM = "TYPE_DAM"
    TYPE_DRINKING_WATER = "TYPE_DRINKING_WATER"
    TYPE_CURRENT = "TYPE_CURRENT"
    TYPE_WATERING_HOLE = "TYPE_WATERING_HOLE"
    TYPE_TECTONIC = "TYPE_TECTONIC"
    TYPE_WATERING_HOLE_DEPRECATED = "TYPE_WATERING_HOLE_DEPRECATED"
    TYPE_VOLCANO = "TYPE_VOLCANO"
    TYPE_LAVA_FIELD = "TYPE_LAVA_FIELD"
    TYPE_FISSURE = "TYPE_FISSURE"
    TYPE_FAULT = "TYPE_FAULT"
    TYPE_LAND_MASS = "TYPE_LAND_MASS"
    TYPE_CONTINENT = "TYPE_CONTINENT"
    TYPE_ISLAND = "TYPE_ISLAND"
    TYPE_ATOLL = "TYPE_ATOLL"
    TYPE_OCEAN_ROCK_EXPOSED = "TYPE_OCEAN_ROCK_EXPOSED"
    TYPE_CAY = "TYPE_CAY"
    TYPE_PENINSULA = "TYPE_PENINSULA"
    TYPE_ISTHMUS = "TYPE_ISTHMUS"
    TYPE_ELEVATED = "TYPE_ELEVATED"
    TYPE_PEAK = "TYPE_PEAK"
    TYPE_NUNATAK = "TYPE_NUNATAK"
    TYPE_SPUR = "TYPE_SPUR"
    TYPE_PASS = "TYPE_PASS"
    TYPE_PLATEAU = "TYPE_PLATEAU"
    TYPE_RIDGE = "TYPE_RIDGE"
    TYPE_RAVINE = "TYPE_RAVINE"
    TYPE_CRATER = "TYPE_CRATER"
    TYPE_KARST = "TYPE_KARST"
    TYPE_CLIFF = "TYPE_CLIFF"
    TYPE_VISTA = "TYPE_VISTA"
    TYPE_DIGITAL_ELEVATION_MODEL = "TYPE_DIGITAL_ELEVATION_MODEL"
    TYPE_UPLAND = "TYPE_UPLAND"
    TYPE_TERRACE = "TYPE_TERRACE"
    TYPE_SLOPE = "TYPE_SLOPE"
    TYPE_CONTOUR_LINE = "TYPE_CONTOUR_LINE"
    TYPE_PAN = "TYPE_PAN"
    TYPE_UNSTABLE_HILLSIDE = "TYPE_UNSTABLE_HILLSIDE"
    TYPE_MOUNTAIN_RANGE = "TYPE_MOUNTAIN_RANGE"
    TYPE_UNDERSEA = "TYPE_UNDERSEA"
    TYPE_SUBMARINE_SEAMOUNT = "TYPE_SUBMARINE_SEAMOUNT"
    TYPE_SUBMARINE_RIDGE = "TYPE_SUBMARINE_RIDGE"
    TYPE_SUBMARINE_GAP = "TYPE_SUBMARINE_GAP"
    TYPE_SUBMARINE_PLATEAU = "TYPE_SUBMARINE_PLATEAU"
    TYPE_SUBMARINE_DEEP = "TYPE_SUBMARINE_DEEP"
    TYPE_SUBMARINE_VALLEY = "TYPE_SUBMARINE_VALLEY"
    TYPE_SUBMARINE_BASIN = "TYPE_SUBMARINE_BASIN"
    TYPE_SUBMARINE_SLOPE = "TYPE_SUBMARINE_SLOPE"
    TYPE_SUBMARINE_CLIFF = "TYPE_SUBMARINE_CLIFF"
    TYPE_SUBMARINE_PLAIN = "TYPE_SUBMARINE_PLAIN"
    TYPE_SUBMARINE_FRACTURE_ZONE = "TYPE_SUBMARINE_FRACTURE_ZONE"
    TYPE_CAVE = "TYPE_CAVE"
    TYPE_ROCK = "TYPE_ROCK"
    TYPE_ARCHIPELAGO = "TYPE_ARCHIPELAGO"
    TYPE_POSTAL = "TYPE_POSTAL"
    TYPE_POSTAL_CODE = "TYPE_POSTAL_CODE"
    TYPE_POSTAL_CODE_PREFIX = "TYPE_POSTAL_CODE_PREFIX"
    TYPE_PREMISE = "TYPE_PREMISE"
    TYPE_SUB_PREMISE = "TYPE_SUB_PREMISE"
    TYPE_SUITE = "TYPE_SUITE"
    TYPE_POST_TOWN = "TYPE_POST_TOWN"
    TYPE_POSTAL_ROUND = "TYPE_POSTAL_ROUND"
    TYPE_META_FEATURE = "TYPE_META_FEATURE"
    TYPE_DATA_SOURCE = "TYPE_DATA_SOURCE"
    TYPE_LOCALE = "TYPE_LOCALE"
    TYPE_TIMEZONE = "TYPE_TIMEZONE"
    TYPE_BUSINESS_CHAIN = "TYPE_BUSINESS_CHAIN"
    TYPE_PHONE_NUMBER_PREFIX = "TYPE_PHONE_NUMBER_PREFIX"
    TYPE_PHONE_NUMBER_AREA_CODE = "TYPE_PHONE_NUMBER_AREA_CODE"
    TYPE_BUSINESS_CORRIDOR = "TYPE_BUSINESS_CORRIDOR"
    TYPE_ADDRESS_TEMPLATE = "TYPE_ADDRESS_TEMPLATE"
    TYPE_TRANSIT_AGENCY = "TYPE_TRANSIT_AGENCY"
    TYPE_FUTURE_GEOMETRY = "TYPE_FUTURE_GEOMETRY"
    TYPE_EVENT = "TYPE_EVENT"
    TYPE_EARTHQUAKE = "TYPE_EARTHQUAKE"
    TYPE_HURRICANE = "TYPE_HURRICANE"
    TYPE_WEATHER_CONDITION = "TYPE_WEATHER_CONDITION"
    TYPE_TRANSIENT = "TYPE_TRANSIENT"
    TYPE_ENTRANCE = "TYPE_ENTRANCE"
    TYPE_CARTOGRAPHIC = "TYPE_CARTOGRAPHIC"
    TYPE_HIGH_TENSION = "TYPE_HIGH_TENSION"
    TYPE_SKI_TRAIL = "TYPE_SKI_TRAIL"
    TYPE_SKI_LIFT = "TYPE_SKI_LIFT"
    TYPE_SKI_BOUNDARY = "TYPE_SKI_BOUNDARY"
    TYPE_WATERSHED_BOUNDARY = "TYPE_WATERSHED_BOUNDARY"
    TYPE_TARMAC = "TYPE_TARMAC"
    TYPE_WALL = "TYPE_WALL"
    TYPE_PICNIC_AREA = "TYPE_PICNIC_AREA"
    TYPE_PLAY_GROUND = "TYPE_PLAY_GROUND"
    TYPE_TRAIL_HEAD = "TYPE_TRAIL_HEAD"
    TYPE_GOLF_TEEING_GROUND = "TYPE_GOLF_TEEING_GROUND"
    TYPE_GOLF_PUTTING_GREEN = "TYPE_GOLF_PUTTING_GREEN"
    TYPE_GOLF_ROUGH = "TYPE_GOLF_ROUGH"
    TYPE_GOLF_SAND_BUNKER = "TYPE_GOLF_SAND_BUNKER"
    TYPE_GOLF_FAIRWAY = "TYPE_GOLF_FAIRWAY"
    TYPE_GOLF_HOLE = "TYPE_GOLF_HOLE"
    TYPE_DEPRECATED_GOLF_SHOP = "TYPE_DEPRECATED_GOLF_SHOP"
    TYPE_CAMPING_SITE = "TYPE_CAMPING_SITE"
    TYPE_DESIGNATED_BARBECUE_PIT = "TYPE_DESIGNATED_BARBECUE_PIT"
    TYPE_DESIGNATED_COOKING_AREA = "TYPE_DESIGNATED_COOKING_AREA"
    TYPE_CAMPFIRE_PIT = "TYPE_CAMPFIRE_PIT"
    TYPE_WATER_FOUNTAIN = "TYPE_WATER_FOUNTAIN"
    TYPE_LITTER_RECEPTACLE = "TYPE_LITTER_RECEPTACLE"
    TYPE_LOCKER_AREA = "TYPE_LOCKER_AREA"
    TYPE_ANIMAL_ENCLOSURE = "TYPE_ANIMAL_ENCLOSURE"
    TYPE_CARTOGRAPHIC_LINE = "TYPE_CARTOGRAPHIC_LINE"
    TYPE_ESTABLISHMENT = "TYPE_ESTABLISHMENT"
    TYPE_ESTABLISHMENT_GROUNDS = "TYPE_ESTABLISHMENT_GROUNDS"
    TYPE_ESTABLISHMENT_BUILDING = "TYPE_ESTABLISHMENT_BUILDING"
    TYPE_ESTABLISHMENT_POI = "TYPE_ESTABLISHMENT_POI"
    TYPE_ESTABLISHMENT_SERVICE = "TYPE_ESTABLISHMENT_SERVICE"
    TYPE_CELESTIAL = "TYPE_CELESTIAL"
    TYPE_ROAD_MONITOR = "TYPE_ROAD_MONITOR"
    TYPE_PUBLIC_SPACES_AND_MONUMENTS = "TYPE_PUBLIC_SPACES_AND_MONUMENTS"
    TYPE_STATUE = "TYPE_STATUE"
    TYPE_TOWN_SQUARE = "TYPE_TOWN_SQUARE"
    TYPE_LEVEL = "TYPE_LEVEL"
    TYPE_COMPOUND = "TYPE_COMPOUND"
    TYPE_COMPOUND_GROUNDS = "TYPE_COMPOUND_GROUNDS"
    TYPE_COMPOUND_BUILDING = "TYPE_COMPOUND_BUILDING"
    TYPE_COMPOUND_SECTION = "TYPE_COMPOUND_SECTION"
    TYPE_TERMINAL_POINT = "TYPE_TERMINAL_POINT"
    TYPE_REGULATED_AREA = "TYPE_REGULATED_AREA"
    TYPE_LOGICAL_BORDER = "TYPE_LOGICAL_BORDER"
    TYPE_DO_NOT_USE_RESERVED_TO_CATCH_GENERATED_FILES = "TYPE_DO_NOT_USE_RESERVED_TO_CATCH_GENERATED_FILES"
    TYPE_UNKNOWN = "TYPE_UNKNOWN"

    def visit(
        self,
        type_any: typing.Callable[[], T_Result],
        type_transportation: typing.Callable[[], T_Result],
        type_route: typing.Callable[[], T_Result],
        type_deprecated_highway_do_not_use: typing.Callable[[], T_Result],
        type_highway: typing.Callable[[], T_Result],
        type_highway1: typing.Callable[[], T_Result],
        type_highway2: typing.Callable[[], T_Result],
        type_highway3: typing.Callable[[], T_Result],
        type_highway4: typing.Callable[[], T_Result],
        type_highway5: typing.Callable[[], T_Result],
        type_highway6: typing.Callable[[], T_Result],
        type_highway7: typing.Callable[[], T_Result],
        type_highway8: typing.Callable[[], T_Result],
        type_highway9: typing.Callable[[], T_Result],
        type_bicycle_route: typing.Callable[[], T_Result],
        type_trail: typing.Callable[[], T_Result],
        type_segment: typing.Callable[[], T_Result],
        type_road: typing.Callable[[], T_Result],
        type_railway: typing.Callable[[], T_Result],
        type_standard_track: typing.Callable[[], T_Result],
        type_jr_track: typing.Callable[[], T_Result],
        type_narrow_track: typing.Callable[[], T_Result],
        type_monorail_track: typing.Callable[[], T_Result],
        type_subway_track: typing.Callable[[], T_Result],
        type_light_rail_track: typing.Callable[[], T_Result],
        type_broad_track: typing.Callable[[], T_Result],
        type_high_speed_rail: typing.Callable[[], T_Result],
        type_trolley_track: typing.Callable[[], T_Result],
        type_ferry: typing.Callable[[], T_Result],
        type_ferry_boat: typing.Callable[[], T_Result],
        type_ferry_train: typing.Callable[[], T_Result],
        type_virtual_segment: typing.Callable[[], T_Result],
        type_intersection: typing.Callable[[], T_Result],
        type_transit: typing.Callable[[], T_Result],
        type_transit_station: typing.Callable[[], T_Result],
        type_bus_station: typing.Callable[[], T_Result],
        type_tramway_station: typing.Callable[[], T_Result],
        type_train_station: typing.Callable[[], T_Result],
        type_subway_station: typing.Callable[[], T_Result],
        type_ferry_terminal: typing.Callable[[], T_Result],
        type_airport: typing.Callable[[], T_Result],
        type_airport_civil: typing.Callable[[], T_Result],
        type_airport_military: typing.Callable[[], T_Result],
        type_airport_mixed: typing.Callable[[], T_Result],
        type_heliport: typing.Callable[[], T_Result],
        type_seaplane_base: typing.Callable[[], T_Result],
        type_airstrip: typing.Callable[[], T_Result],
        type_cable_car_station: typing.Callable[[], T_Result],
        type_gondola_lift_station: typing.Callable[[], T_Result],
        type_funicular_station: typing.Callable[[], T_Result],
        type_special_station: typing.Callable[[], T_Result],
        type_horse_carriage_station: typing.Callable[[], T_Result],
        type_monorail_station: typing.Callable[[], T_Result],
        type_seaport: typing.Callable[[], T_Result],
        type_transit_stop: typing.Callable[[], T_Result],
        type_transit_trip: typing.Callable[[], T_Result],
        type_transit_departure: typing.Callable[[], T_Result],
        type_transit_leg: typing.Callable[[], T_Result],
        type_transit_line: typing.Callable[[], T_Result],
        type_transit_agency_deprecated_value: typing.Callable[[], T_Result],
        type_transit_transfer: typing.Callable[[], T_Result],
        type_segment_path: typing.Callable[[], T_Result],
        type_road_sign: typing.Callable[[], T_Result],
        type_intersection_group: typing.Callable[[], T_Result],
        type_pathway: typing.Callable[[], T_Result],
        type_restriction_group: typing.Callable[[], T_Result],
        type_toll_cluster: typing.Callable[[], T_Result],
        type_political: typing.Callable[[], T_Result],
        type_country: typing.Callable[[], T_Result],
        type_administrative_area: typing.Callable[[], T_Result],
        type_administrative_area1: typing.Callable[[], T_Result],
        type_us_state: typing.Callable[[], T_Result],
        type_gb_country: typing.Callable[[], T_Result],
        type_jp_todoufuken: typing.Callable[[], T_Result],
        type_administrative_area2: typing.Callable[[], T_Result],
        type_gb_former_postal_county: typing.Callable[[], T_Result],
        type_gb_traditional_county: typing.Callable[[], T_Result],
        type_administrative_area3: typing.Callable[[], T_Result],
        type_administrative_area4: typing.Callable[[], T_Result],
        type_administrative_area5: typing.Callable[[], T_Result],
        type_administrative_area6: typing.Callable[[], T_Result],
        type_administrative_area7: typing.Callable[[], T_Result],
        type_administrative_area8: typing.Callable[[], T_Result],
        type_administrative_area9: typing.Callable[[], T_Result],
        type_colloquial_area: typing.Callable[[], T_Result],
        type_reservation: typing.Callable[[], T_Result],
        type_locality: typing.Callable[[], T_Result],
        type_gb_post_town: typing.Callable[[], T_Result],
        type_jp_gun: typing.Callable[[], T_Result],
        type_jp_shikuchouson: typing.Callable[[], T_Result],
        type_jp_sub_shikuchouson: typing.Callable[[], T_Result],
        type_colloquial_city: typing.Callable[[], T_Result],
        type_sublocality: typing.Callable[[], T_Result],
        type_us_borough: typing.Callable[[], T_Result],
        type_gb_dependent_locality: typing.Callable[[], T_Result],
        type_jp_ooaza: typing.Callable[[], T_Result],
        type_jp_koaza: typing.Callable[[], T_Result],
        type_jp_gaiku: typing.Callable[[], T_Result],
        type_gb_double_dependent_locality: typing.Callable[[], T_Result],
        type_jp_chiban: typing.Callable[[], T_Result],
        type_jp_edaban: typing.Callable[[], T_Result],
        type_sublocality1: typing.Callable[[], T_Result],
        type_sublocality2: typing.Callable[[], T_Result],
        type_sublocality3: typing.Callable[[], T_Result],
        type_sublocality4: typing.Callable[[], T_Result],
        type_sublocality5: typing.Callable[[], T_Result],
        type_neighborhood: typing.Callable[[], T_Result],
        type_constituency: typing.Callable[[], T_Result],
        type_designated_market_area: typing.Callable[[], T_Result],
        type_school_district: typing.Callable[[], T_Result],
        type_land_parcel: typing.Callable[[], T_Result],
        type_disputed_area: typing.Callable[[], T_Result],
        type_police_jurisdiction: typing.Callable[[], T_Result],
        type_statistical_area: typing.Callable[[], T_Result],
        type_constituency_future: typing.Callable[[], T_Result],
        type_park: typing.Callable[[], T_Result],
        type_golf_course: typing.Callable[[], T_Result],
        type_local_park: typing.Callable[[], T_Result],
        type_national_park: typing.Callable[[], T_Result],
        type_us_national_park: typing.Callable[[], T_Result],
        type_us_national_monument: typing.Callable[[], T_Result],
        type_national_forest: typing.Callable[[], T_Result],
        type_provincial_park: typing.Callable[[], T_Result],
        type_provincial_forest: typing.Callable[[], T_Result],
        type_campgrounds: typing.Callable[[], T_Result],
        type_hiking_area: typing.Callable[[], T_Result],
        type_business: typing.Callable[[], T_Result],
        type_government: typing.Callable[[], T_Result],
        type_border_crossing: typing.Callable[[], T_Result],
        type_city_hall: typing.Callable[[], T_Result],
        type_courthouse: typing.Callable[[], T_Result],
        type_embassy: typing.Callable[[], T_Result],
        type_library: typing.Callable[[], T_Result],
        type_school: typing.Callable[[], T_Result],
        type_university: typing.Callable[[], T_Result],
        type_emergency: typing.Callable[[], T_Result],
        type_hospital: typing.Callable[[], T_Result],
        type_pharmacy: typing.Callable[[], T_Result],
        type_police: typing.Callable[[], T_Result],
        type_fire: typing.Callable[[], T_Result],
        type_doctor: typing.Callable[[], T_Result],
        type_dentist: typing.Callable[[], T_Result],
        type_veterinarian: typing.Callable[[], T_Result],
        type_travel_service: typing.Callable[[], T_Result],
        type_lodging: typing.Callable[[], T_Result],
        type_restaurant: typing.Callable[[], T_Result],
        type_gas_station: typing.Callable[[], T_Result],
        type_parking: typing.Callable[[], T_Result],
        type_post_office: typing.Callable[[], T_Result],
        type_rest_area: typing.Callable[[], T_Result],
        type_cash_machine: typing.Callable[[], T_Result],
        type_car_rental: typing.Callable[[], T_Result],
        type_car_repair: typing.Callable[[], T_Result],
        type_shopping: typing.Callable[[], T_Result],
        type_grocery: typing.Callable[[], T_Result],
        type_tourist_destination: typing.Callable[[], T_Result],
        type_eco_tourist_destination: typing.Callable[[], T_Result],
        type_bird_watching: typing.Callable[[], T_Result],
        type_fishing: typing.Callable[[], T_Result],
        type_hunting: typing.Callable[[], T_Result],
        type_nature_reserve: typing.Callable[[], T_Result],
        type_temple: typing.Callable[[], T_Result],
        type_church: typing.Callable[[], T_Result],
        type_gurudwara: typing.Callable[[], T_Result],
        type_hindu_temple: typing.Callable[[], T_Result],
        type_mosque: typing.Callable[[], T_Result],
        type_synagogue: typing.Callable[[], T_Result],
        type_stadium: typing.Callable[[], T_Result],
        type_bar: typing.Callable[[], T_Result],
        type_movie_rental: typing.Callable[[], T_Result],
        type_coffee: typing.Callable[[], T_Result],
        type_golf: typing.Callable[[], T_Result],
        type_bank: typing.Callable[[], T_Result],
        type_doodle: typing.Callable[[], T_Result],
        type_grounds: typing.Callable[[], T_Result],
        type_airport_grounds: typing.Callable[[], T_Result],
        type_building_grounds: typing.Callable[[], T_Result],
        type_cemetery: typing.Callable[[], T_Result],
        type_hospital_grounds: typing.Callable[[], T_Result],
        type_industrial: typing.Callable[[], T_Result],
        type_military: typing.Callable[[], T_Result],
        type_shopping_center: typing.Callable[[], T_Result],
        type_sports_complex: typing.Callable[[], T_Result],
        type_university_grounds: typing.Callable[[], T_Result],
        type_deprecated_tarmac: typing.Callable[[], T_Result],
        type_enclosed_traffic_area: typing.Callable[[], T_Result],
        type_parking_lot: typing.Callable[[], T_Result],
        type_parking_garage: typing.Callable[[], T_Result],
        type_off_road_area: typing.Callable[[], T_Result],
        type_border: typing.Callable[[], T_Result],
        type_building: typing.Callable[[], T_Result],
        type_geocoded_address: typing.Callable[[], T_Result],
        type_natural_feature: typing.Callable[[], T_Result],
        type_terrain: typing.Callable[[], T_Result],
        type_sand: typing.Callable[[], T_Result],
        type_beach: typing.Callable[[], T_Result],
        type_dune: typing.Callable[[], T_Result],
        type_rocky: typing.Callable[[], T_Result],
        type_ice: typing.Callable[[], T_Result],
        type_glacier: typing.Callable[[], T_Result],
        type_built_up_area: typing.Callable[[], T_Result],
        type_vegetation: typing.Callable[[], T_Result],
        type_shrubbery: typing.Callable[[], T_Result],
        type_woods: typing.Callable[[], T_Result],
        type_agricultural: typing.Callable[[], T_Result],
        type_grassland: typing.Callable[[], T_Result],
        type_tundra: typing.Callable[[], T_Result],
        type_desert: typing.Callable[[], T_Result],
        type_salt_flat: typing.Callable[[], T_Result],
        type_water: typing.Callable[[], T_Result],
        type_ocean: typing.Callable[[], T_Result],
        type_bay: typing.Callable[[], T_Result],
        type_bight: typing.Callable[[], T_Result],
        type_lagoon: typing.Callable[[], T_Result],
        type_sea: typing.Callable[[], T_Result],
        type_strait: typing.Callable[[], T_Result],
        type_inlet: typing.Callable[[], T_Result],
        type_fjord: typing.Callable[[], T_Result],
        type_lake: typing.Callable[[], T_Result],
        type_seasonal_lake: typing.Callable[[], T_Result],
        type_reservoir: typing.Callable[[], T_Result],
        type_pond: typing.Callable[[], T_Result],
        type_river: typing.Callable[[], T_Result],
        type_rapids: typing.Callable[[], T_Result],
        type_distributary: typing.Callable[[], T_Result],
        type_confluence: typing.Callable[[], T_Result],
        type_waterfall: typing.Callable[[], T_Result],
        type_spring: typing.Callable[[], T_Result],
        type_geyser: typing.Callable[[], T_Result],
        type_hot_spring: typing.Callable[[], T_Result],
        type_seasonal_river: typing.Callable[[], T_Result],
        type_wadi: typing.Callable[[], T_Result],
        type_estuary: typing.Callable[[], T_Result],
        type_wetland: typing.Callable[[], T_Result],
        type_water_navigation: typing.Callable[[], T_Result],
        type_ford: typing.Callable[[], T_Result],
        type_canal: typing.Callable[[], T_Result],
        type_harbor: typing.Callable[[], T_Result],
        type_channel: typing.Callable[[], T_Result],
        type_reef: typing.Callable[[], T_Result],
        type_reef_flat: typing.Callable[[], T_Result],
        type_reef_growth: typing.Callable[[], T_Result],
        type_reef_extent: typing.Callable[[], T_Result],
        type_reef_rock_submerged: typing.Callable[[], T_Result],
        type_irrigation: typing.Callable[[], T_Result],
        type_dam: typing.Callable[[], T_Result],
        type_drinking_water: typing.Callable[[], T_Result],
        type_current: typing.Callable[[], T_Result],
        type_watering_hole: typing.Callable[[], T_Result],
        type_tectonic: typing.Callable[[], T_Result],
        type_watering_hole_deprecated: typing.Callable[[], T_Result],
        type_volcano: typing.Callable[[], T_Result],
        type_lava_field: typing.Callable[[], T_Result],
        type_fissure: typing.Callable[[], T_Result],
        type_fault: typing.Callable[[], T_Result],
        type_land_mass: typing.Callable[[], T_Result],
        type_continent: typing.Callable[[], T_Result],
        type_island: typing.Callable[[], T_Result],
        type_atoll: typing.Callable[[], T_Result],
        type_ocean_rock_exposed: typing.Callable[[], T_Result],
        type_cay: typing.Callable[[], T_Result],
        type_peninsula: typing.Callable[[], T_Result],
        type_isthmus: typing.Callable[[], T_Result],
        type_elevated: typing.Callable[[], T_Result],
        type_peak: typing.Callable[[], T_Result],
        type_nunatak: typing.Callable[[], T_Result],
        type_spur: typing.Callable[[], T_Result],
        type_pass: typing.Callable[[], T_Result],
        type_plateau: typing.Callable[[], T_Result],
        type_ridge: typing.Callable[[], T_Result],
        type_ravine: typing.Callable[[], T_Result],
        type_crater: typing.Callable[[], T_Result],
        type_karst: typing.Callable[[], T_Result],
        type_cliff: typing.Callable[[], T_Result],
        type_vista: typing.Callable[[], T_Result],
        type_digital_elevation_model: typing.Callable[[], T_Result],
        type_upland: typing.Callable[[], T_Result],
        type_terrace: typing.Callable[[], T_Result],
        type_slope: typing.Callable[[], T_Result],
        type_contour_line: typing.Callable[[], T_Result],
        type_pan: typing.Callable[[], T_Result],
        type_unstable_hillside: typing.Callable[[], T_Result],
        type_mountain_range: typing.Callable[[], T_Result],
        type_undersea: typing.Callable[[], T_Result],
        type_submarine_seamount: typing.Callable[[], T_Result],
        type_submarine_ridge: typing.Callable[[], T_Result],
        type_submarine_gap: typing.Callable[[], T_Result],
        type_submarine_plateau: typing.Callable[[], T_Result],
        type_submarine_deep: typing.Callable[[], T_Result],
        type_submarine_valley: typing.Callable[[], T_Result],
        type_submarine_basin: typing.Callable[[], T_Result],
        type_submarine_slope: typing.Callable[[], T_Result],
        type_submarine_cliff: typing.Callable[[], T_Result],
        type_submarine_plain: typing.Callable[[], T_Result],
        type_submarine_fracture_zone: typing.Callable[[], T_Result],
        type_cave: typing.Callable[[], T_Result],
        type_rock: typing.Callable[[], T_Result],
        type_archipelago: typing.Callable[[], T_Result],
        type_postal: typing.Callable[[], T_Result],
        type_postal_code: typing.Callable[[], T_Result],
        type_postal_code_prefix: typing.Callable[[], T_Result],
        type_premise: typing.Callable[[], T_Result],
        type_sub_premise: typing.Callable[[], T_Result],
        type_suite: typing.Callable[[], T_Result],
        type_post_town: typing.Callable[[], T_Result],
        type_postal_round: typing.Callable[[], T_Result],
        type_meta_feature: typing.Callable[[], T_Result],
        type_data_source: typing.Callable[[], T_Result],
        type_locale: typing.Callable[[], T_Result],
        type_timezone: typing.Callable[[], T_Result],
        type_business_chain: typing.Callable[[], T_Result],
        type_phone_number_prefix: typing.Callable[[], T_Result],
        type_phone_number_area_code: typing.Callable[[], T_Result],
        type_business_corridor: typing.Callable[[], T_Result],
        type_address_template: typing.Callable[[], T_Result],
        type_transit_agency: typing.Callable[[], T_Result],
        type_future_geometry: typing.Callable[[], T_Result],
        type_event: typing.Callable[[], T_Result],
        type_earthquake: typing.Callable[[], T_Result],
        type_hurricane: typing.Callable[[], T_Result],
        type_weather_condition: typing.Callable[[], T_Result],
        type_transient: typing.Callable[[], T_Result],
        type_entrance: typing.Callable[[], T_Result],
        type_cartographic: typing.Callable[[], T_Result],
        type_high_tension: typing.Callable[[], T_Result],
        type_ski_trail: typing.Callable[[], T_Result],
        type_ski_lift: typing.Callable[[], T_Result],
        type_ski_boundary: typing.Callable[[], T_Result],
        type_watershed_boundary: typing.Callable[[], T_Result],
        type_tarmac: typing.Callable[[], T_Result],
        type_wall: typing.Callable[[], T_Result],
        type_picnic_area: typing.Callable[[], T_Result],
        type_play_ground: typing.Callable[[], T_Result],
        type_trail_head: typing.Callable[[], T_Result],
        type_golf_teeing_ground: typing.Callable[[], T_Result],
        type_golf_putting_green: typing.Callable[[], T_Result],
        type_golf_rough: typing.Callable[[], T_Result],
        type_golf_sand_bunker: typing.Callable[[], T_Result],
        type_golf_fairway: typing.Callable[[], T_Result],
        type_golf_hole: typing.Callable[[], T_Result],
        type_deprecated_golf_shop: typing.Callable[[], T_Result],
        type_camping_site: typing.Callable[[], T_Result],
        type_designated_barbecue_pit: typing.Callable[[], T_Result],
        type_designated_cooking_area: typing.Callable[[], T_Result],
        type_campfire_pit: typing.Callable[[], T_Result],
        type_water_fountain: typing.Callable[[], T_Result],
        type_litter_receptacle: typing.Callable[[], T_Result],
        type_locker_area: typing.Callable[[], T_Result],
        type_animal_enclosure: typing.Callable[[], T_Result],
        type_cartographic_line: typing.Callable[[], T_Result],
        type_establishment: typing.Callable[[], T_Result],
        type_establishment_grounds: typing.Callable[[], T_Result],
        type_establishment_building: typing.Callable[[], T_Result],
        type_establishment_poi: typing.Callable[[], T_Result],
        type_establishment_service: typing.Callable[[], T_Result],
        type_celestial: typing.Callable[[], T_Result],
        type_road_monitor: typing.Callable[[], T_Result],
        type_public_spaces_and_monuments: typing.Callable[[], T_Result],
        type_statue: typing.Callable[[], T_Result],
        type_town_square: typing.Callable[[], T_Result],
        type_level: typing.Callable[[], T_Result],
        type_compound: typing.Callable[[], T_Result],
        type_compound_grounds: typing.Callable[[], T_Result],
        type_compound_building: typing.Callable[[], T_Result],
        type_compound_section: typing.Callable[[], T_Result],
        type_terminal_point: typing.Callable[[], T_Result],
        type_regulated_area: typing.Callable[[], T_Result],
        type_logical_border: typing.Callable[[], T_Result],
        type_do_not_use_reserved_to_catch_generated_files: typing.Callable[[], T_Result],
        type_unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ANY:
            return type_any()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSPORTATION:
            return type_transportation()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ROUTE:
            return type_route()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DEPRECATED_HIGHWAY_DO_NOT_USE:
            return type_deprecated_highway_do_not_use()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY:
            return type_highway()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY1:
            return type_highway1()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY2:
            return type_highway2()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY3:
            return type_highway3()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY4:
            return type_highway4()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY5:
            return type_highway5()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY6:
            return type_highway6()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY7:
            return type_highway7()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY8:
            return type_highway8()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGHWAY9:
            return type_highway9()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BICYCLE_ROUTE:
            return type_bicycle_route()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRAIL:
            return type_trail()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SEGMENT:
            return type_segment()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ROAD:
            return type_road()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RAILWAY:
            return type_railway()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_STANDARD_TRACK:
            return type_standard_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JR_TRACK:
            return type_jr_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_NARROW_TRACK:
            return type_narrow_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_MONORAIL_TRACK:
            return type_monorail_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBWAY_TRACK:
            return type_subway_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LIGHT_RAIL_TRACK:
            return type_light_rail_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BROAD_TRACK:
            return type_broad_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGH_SPEED_RAIL:
            return type_high_speed_rail()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TROLLEY_TRACK:
            return type_trolley_track()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FERRY:
            return type_ferry()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FERRY_BOAT:
            return type_ferry_boat()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FERRY_TRAIN:
            return type_ferry_train()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_VIRTUAL_SEGMENT:
            return type_virtual_segment()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_INTERSECTION:
            return type_intersection()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT:
            return type_transit()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_STATION:
            return type_transit_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BUS_STATION:
            return type_bus_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRAMWAY_STATION:
            return type_tramway_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRAIN_STATION:
            return type_train_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBWAY_STATION:
            return type_subway_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FERRY_TERMINAL:
            return type_ferry_terminal()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_AIRPORT:
            return type_airport()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_AIRPORT_CIVIL:
            return type_airport_civil()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_AIRPORT_MILITARY:
            return type_airport_military()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_AIRPORT_MIXED:
            return type_airport_mixed()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HELIPORT:
            return type_heliport()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SEAPLANE_BASE:
            return type_seaplane_base()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_AIRSTRIP:
            return type_airstrip()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CABLE_CAR_STATION:
            return type_cable_car_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GONDOLA_LIFT_STATION:
            return type_gondola_lift_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FUNICULAR_STATION:
            return type_funicular_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SPECIAL_STATION:
            return type_special_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HORSE_CARRIAGE_STATION:
            return type_horse_carriage_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_MONORAIL_STATION:
            return type_monorail_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SEAPORT:
            return type_seaport()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_STOP:
            return type_transit_stop()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_TRIP:
            return type_transit_trip()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_DEPARTURE:
            return type_transit_departure()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_LEG:
            return type_transit_leg()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_LINE:
            return type_transit_line()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_AGENCY_DEPRECATED_VALUE:
            return type_transit_agency_deprecated_value()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_TRANSFER:
            return type_transit_transfer()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SEGMENT_PATH:
            return type_segment_path()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ROAD_SIGN:
            return type_road_sign()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_INTERSECTION_GROUP:
            return type_intersection_group()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PATHWAY:
            return type_pathway()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RESTRICTION_GROUP:
            return type_restriction_group()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TOLL_CLUSTER:
            return type_toll_cluster()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POLITICAL:
            return type_political()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COUNTRY:
            return type_country()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA:
            return type_administrative_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA1:
            return type_administrative_area1()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_US_STATE:
            return type_us_state()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GB_COUNTRY:
            return type_gb_country()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_TODOUFUKEN:
            return type_jp_todoufuken()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA2:
            return type_administrative_area2()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GB_FORMER_POSTAL_COUNTY:
            return type_gb_former_postal_county()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GB_TRADITIONAL_COUNTY:
            return type_gb_traditional_county()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA3:
            return type_administrative_area3()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA4:
            return type_administrative_area4()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA5:
            return type_administrative_area5()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA6:
            return type_administrative_area6()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA7:
            return type_administrative_area7()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA8:
            return type_administrative_area8()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADMINISTRATIVE_AREA9:
            return type_administrative_area9()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COLLOQUIAL_AREA:
            return type_colloquial_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RESERVATION:
            return type_reservation()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LOCALITY:
            return type_locality()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GB_POST_TOWN:
            return type_gb_post_town()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_GUN:
            return type_jp_gun()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_SHIKUCHOUSON:
            return type_jp_shikuchouson()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_SUB_SHIKUCHOUSON:
            return type_jp_sub_shikuchouson()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COLLOQUIAL_CITY:
            return type_colloquial_city()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBLOCALITY:
            return type_sublocality()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_US_BOROUGH:
            return type_us_borough()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GB_DEPENDENT_LOCALITY:
            return type_gb_dependent_locality()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_OOAZA:
            return type_jp_ooaza()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_KOAZA:
            return type_jp_koaza()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_GAIKU:
            return type_jp_gaiku()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GB_DOUBLE_DEPENDENT_LOCALITY:
            return type_gb_double_dependent_locality()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_CHIBAN:
            return type_jp_chiban()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_JP_EDABAN:
            return type_jp_edaban()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBLOCALITY1:
            return type_sublocality1()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBLOCALITY2:
            return type_sublocality2()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBLOCALITY3:
            return type_sublocality3()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBLOCALITY4:
            return type_sublocality4()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBLOCALITY5:
            return type_sublocality5()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_NEIGHBORHOOD:
            return type_neighborhood()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CONSTITUENCY:
            return type_constituency()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DESIGNATED_MARKET_AREA:
            return type_designated_market_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SCHOOL_DISTRICT:
            return type_school_district()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LAND_PARCEL:
            return type_land_parcel()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DISPUTED_AREA:
            return type_disputed_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POLICE_JURISDICTION:
            return type_police_jurisdiction()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_STATISTICAL_AREA:
            return type_statistical_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CONSTITUENCY_FUTURE:
            return type_constituency_future()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PARK:
            return type_park()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF_COURSE:
            return type_golf_course()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LOCAL_PARK:
            return type_local_park()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_NATIONAL_PARK:
            return type_national_park()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_US_NATIONAL_PARK:
            return type_us_national_park()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_US_NATIONAL_MONUMENT:
            return type_us_national_monument()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_NATIONAL_FOREST:
            return type_national_forest()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PROVINCIAL_PARK:
            return type_provincial_park()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PROVINCIAL_FOREST:
            return type_provincial_forest()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CAMPGROUNDS:
            return type_campgrounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIKING_AREA:
            return type_hiking_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BUSINESS:
            return type_business()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOVERNMENT:
            return type_government()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BORDER_CROSSING:
            return type_border_crossing()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CITY_HALL:
            return type_city_hall()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COURTHOUSE:
            return type_courthouse()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_EMBASSY:
            return type_embassy()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LIBRARY:
            return type_library()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SCHOOL:
            return type_school()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_UNIVERSITY:
            return type_university()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_EMERGENCY:
            return type_emergency()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HOSPITAL:
            return type_hospital()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PHARMACY:
            return type_pharmacy()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POLICE:
            return type_police()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FIRE:
            return type_fire()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DOCTOR:
            return type_doctor()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DENTIST:
            return type_dentist()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_VETERINARIAN:
            return type_veterinarian()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRAVEL_SERVICE:
            return type_travel_service()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LODGING:
            return type_lodging()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RESTAURANT:
            return type_restaurant()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GAS_STATION:
            return type_gas_station()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PARKING:
            return type_parking()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POST_OFFICE:
            return type_post_office()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_REST_AREA:
            return type_rest_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CASH_MACHINE:
            return type_cash_machine()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CAR_RENTAL:
            return type_car_rental()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CAR_REPAIR:
            return type_car_repair()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SHOPPING:
            return type_shopping()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GROCERY:
            return type_grocery()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TOURIST_DESTINATION:
            return type_tourist_destination()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ECO_TOURIST_DESTINATION:
            return type_eco_tourist_destination()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BIRD_WATCHING:
            return type_bird_watching()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FISHING:
            return type_fishing()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HUNTING:
            return type_hunting()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_NATURE_RESERVE:
            return type_nature_reserve()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TEMPLE:
            return type_temple()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CHURCH:
            return type_church()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GURUDWARA:
            return type_gurudwara()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HINDU_TEMPLE:
            return type_hindu_temple()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_MOSQUE:
            return type_mosque()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SYNAGOGUE:
            return type_synagogue()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_STADIUM:
            return type_stadium()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BAR:
            return type_bar()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_MOVIE_RENTAL:
            return type_movie_rental()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COFFEE:
            return type_coffee()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF:
            return type_golf()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BANK:
            return type_bank()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DOODLE:
            return type_doodle()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GROUNDS:
            return type_grounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_AIRPORT_GROUNDS:
            return type_airport_grounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BUILDING_GROUNDS:
            return type_building_grounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CEMETERY:
            return type_cemetery()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HOSPITAL_GROUNDS:
            return type_hospital_grounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_INDUSTRIAL:
            return type_industrial()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_MILITARY:
            return type_military()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SHOPPING_CENTER:
            return type_shopping_center()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SPORTS_COMPLEX:
            return type_sports_complex()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_UNIVERSITY_GROUNDS:
            return type_university_grounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DEPRECATED_TARMAC:
            return type_deprecated_tarmac()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ENCLOSED_TRAFFIC_AREA:
            return type_enclosed_traffic_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PARKING_LOT:
            return type_parking_lot()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PARKING_GARAGE:
            return type_parking_garage()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_OFF_ROAD_AREA:
            return type_off_road_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BORDER:
            return type_border()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BUILDING:
            return type_building()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GEOCODED_ADDRESS:
            return type_geocoded_address()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_NATURAL_FEATURE:
            return type_natural_feature()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TERRAIN:
            return type_terrain()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SAND:
            return type_sand()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BEACH:
            return type_beach()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DUNE:
            return type_dune()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ROCKY:
            return type_rocky()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ICE:
            return type_ice()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GLACIER:
            return type_glacier()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BUILT_UP_AREA:
            return type_built_up_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_VEGETATION:
            return type_vegetation()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SHRUBBERY:
            return type_shrubbery()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WOODS:
            return type_woods()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_AGRICULTURAL:
            return type_agricultural()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GRASSLAND:
            return type_grassland()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TUNDRA:
            return type_tundra()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DESERT:
            return type_desert()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SALT_FLAT:
            return type_salt_flat()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WATER:
            return type_water()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_OCEAN:
            return type_ocean()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BAY:
            return type_bay()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BIGHT:
            return type_bight()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LAGOON:
            return type_lagoon()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SEA:
            return type_sea()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_STRAIT:
            return type_strait()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_INLET:
            return type_inlet()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FJORD:
            return type_fjord()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LAKE:
            return type_lake()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SEASONAL_LAKE:
            return type_seasonal_lake()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RESERVOIR:
            return type_reservoir()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POND:
            return type_pond()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RIVER:
            return type_river()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RAPIDS:
            return type_rapids()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DISTRIBUTARY:
            return type_distributary()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CONFLUENCE:
            return type_confluence()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WATERFALL:
            return type_waterfall()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SPRING:
            return type_spring()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GEYSER:
            return type_geyser()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HOT_SPRING:
            return type_hot_spring()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SEASONAL_RIVER:
            return type_seasonal_river()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WADI:
            return type_wadi()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ESTUARY:
            return type_estuary()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WETLAND:
            return type_wetland()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WATER_NAVIGATION:
            return type_water_navigation()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FORD:
            return type_ford()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CANAL:
            return type_canal()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HARBOR:
            return type_harbor()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CHANNEL:
            return type_channel()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_REEF:
            return type_reef()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_REEF_FLAT:
            return type_reef_flat()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_REEF_GROWTH:
            return type_reef_growth()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_REEF_EXTENT:
            return type_reef_extent()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_REEF_ROCK_SUBMERGED:
            return type_reef_rock_submerged()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_IRRIGATION:
            return type_irrigation()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DAM:
            return type_dam()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DRINKING_WATER:
            return type_drinking_water()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CURRENT:
            return type_current()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WATERING_HOLE:
            return type_watering_hole()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TECTONIC:
            return type_tectonic()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WATERING_HOLE_DEPRECATED:
            return type_watering_hole_deprecated()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_VOLCANO:
            return type_volcano()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LAVA_FIELD:
            return type_lava_field()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FISSURE:
            return type_fissure()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FAULT:
            return type_fault()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LAND_MASS:
            return type_land_mass()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CONTINENT:
            return type_continent()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ISLAND:
            return type_island()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ATOLL:
            return type_atoll()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_OCEAN_ROCK_EXPOSED:
            return type_ocean_rock_exposed()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CAY:
            return type_cay()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PENINSULA:
            return type_peninsula()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ISTHMUS:
            return type_isthmus()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ELEVATED:
            return type_elevated()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PEAK:
            return type_peak()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_NUNATAK:
            return type_nunatak()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SPUR:
            return type_spur()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PASS:
            return type_pass()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PLATEAU:
            return type_plateau()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RIDGE:
            return type_ridge()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_RAVINE:
            return type_ravine()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CRATER:
            return type_crater()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_KARST:
            return type_karst()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CLIFF:
            return type_cliff()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_VISTA:
            return type_vista()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DIGITAL_ELEVATION_MODEL:
            return type_digital_elevation_model()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_UPLAND:
            return type_upland()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TERRACE:
            return type_terrace()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SLOPE:
            return type_slope()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CONTOUR_LINE:
            return type_contour_line()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PAN:
            return type_pan()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_UNSTABLE_HILLSIDE:
            return type_unstable_hillside()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_MOUNTAIN_RANGE:
            return type_mountain_range()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_UNDERSEA:
            return type_undersea()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_SEAMOUNT:
            return type_submarine_seamount()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_RIDGE:
            return type_submarine_ridge()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_GAP:
            return type_submarine_gap()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_PLATEAU:
            return type_submarine_plateau()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_DEEP:
            return type_submarine_deep()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_VALLEY:
            return type_submarine_valley()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_BASIN:
            return type_submarine_basin()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_SLOPE:
            return type_submarine_slope()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_CLIFF:
            return type_submarine_cliff()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_PLAIN:
            return type_submarine_plain()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUBMARINE_FRACTURE_ZONE:
            return type_submarine_fracture_zone()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CAVE:
            return type_cave()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ROCK:
            return type_rock()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ARCHIPELAGO:
            return type_archipelago()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POSTAL:
            return type_postal()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POSTAL_CODE:
            return type_postal_code()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POSTAL_CODE_PREFIX:
            return type_postal_code_prefix()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PREMISE:
            return type_premise()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUB_PREMISE:
            return type_sub_premise()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SUITE:
            return type_suite()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POST_TOWN:
            return type_post_town()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_POSTAL_ROUND:
            return type_postal_round()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_META_FEATURE:
            return type_meta_feature()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DATA_SOURCE:
            return type_data_source()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LOCALE:
            return type_locale()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TIMEZONE:
            return type_timezone()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BUSINESS_CHAIN:
            return type_business_chain()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PHONE_NUMBER_PREFIX:
            return type_phone_number_prefix()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PHONE_NUMBER_AREA_CODE:
            return type_phone_number_area_code()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_BUSINESS_CORRIDOR:
            return type_business_corridor()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ADDRESS_TEMPLATE:
            return type_address_template()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIT_AGENCY:
            return type_transit_agency()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_FUTURE_GEOMETRY:
            return type_future_geometry()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_EVENT:
            return type_event()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_EARTHQUAKE:
            return type_earthquake()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HURRICANE:
            return type_hurricane()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WEATHER_CONDITION:
            return type_weather_condition()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRANSIENT:
            return type_transient()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ENTRANCE:
            return type_entrance()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CARTOGRAPHIC:
            return type_cartographic()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_HIGH_TENSION:
            return type_high_tension()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SKI_TRAIL:
            return type_ski_trail()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SKI_LIFT:
            return type_ski_lift()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_SKI_BOUNDARY:
            return type_ski_boundary()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WATERSHED_BOUNDARY:
            return type_watershed_boundary()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TARMAC:
            return type_tarmac()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WALL:
            return type_wall()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PICNIC_AREA:
            return type_picnic_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PLAY_GROUND:
            return type_play_ground()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TRAIL_HEAD:
            return type_trail_head()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF_TEEING_GROUND:
            return type_golf_teeing_ground()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF_PUTTING_GREEN:
            return type_golf_putting_green()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF_ROUGH:
            return type_golf_rough()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF_SAND_BUNKER:
            return type_golf_sand_bunker()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF_FAIRWAY:
            return type_golf_fairway()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_GOLF_HOLE:
            return type_golf_hole()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DEPRECATED_GOLF_SHOP:
            return type_deprecated_golf_shop()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CAMPING_SITE:
            return type_camping_site()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DESIGNATED_BARBECUE_PIT:
            return type_designated_barbecue_pit()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DESIGNATED_COOKING_AREA:
            return type_designated_cooking_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CAMPFIRE_PIT:
            return type_campfire_pit()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_WATER_FOUNTAIN:
            return type_water_fountain()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LITTER_RECEPTACLE:
            return type_litter_receptacle()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LOCKER_AREA:
            return type_locker_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ANIMAL_ENCLOSURE:
            return type_animal_enclosure()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CARTOGRAPHIC_LINE:
            return type_cartographic_line()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ESTABLISHMENT:
            return type_establishment()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ESTABLISHMENT_GROUNDS:
            return type_establishment_grounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ESTABLISHMENT_BUILDING:
            return type_establishment_building()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ESTABLISHMENT_POI:
            return type_establishment_poi()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ESTABLISHMENT_SERVICE:
            return type_establishment_service()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_CELESTIAL:
            return type_celestial()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_ROAD_MONITOR:
            return type_road_monitor()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_PUBLIC_SPACES_AND_MONUMENTS:
            return type_public_spaces_and_monuments()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_STATUE:
            return type_statue()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TOWN_SQUARE:
            return type_town_square()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LEVEL:
            return type_level()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COMPOUND:
            return type_compound()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COMPOUND_GROUNDS:
            return type_compound_grounds()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COMPOUND_BUILDING:
            return type_compound_building()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_COMPOUND_SECTION:
            return type_compound_section()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_TERMINAL_POINT:
            return type_terminal_point()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_REGULATED_AREA:
            return type_regulated_area()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_LOGICAL_BORDER:
            return type_logical_border()
        if (
            self
            is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_DO_NOT_USE_RESERVED_TO_CATCH_GENERATED_FILES
        ):
            return type_do_not_use_reserved_to_catch_generated_files()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsLocationType.TYPE_UNKNOWN:
            return type_unknown()
