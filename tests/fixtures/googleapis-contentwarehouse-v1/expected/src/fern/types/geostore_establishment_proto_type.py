

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreEstablishmentProtoType(enum.StrEnum):
    """
    ** DEPRECATED ** This is deprecated in favor of the top-level (in FeatureProto) set of GConcepts. The type of establishment -- see comments above.
    """

    TYPE_ANY = "TYPE_ANY"
    TYPE_UNDEFINED = "TYPE_UNDEFINED"
    TYPE_DEPRECATED_AVIATION = "TYPE_DEPRECATED_AVIATION"
    TYPE_BUSINESS = "TYPE_BUSINESS"
    TYPE_TRAVEL_SERVICE = "TYPE_TRAVEL_SERVICE"
    TYPE_LODGING = "TYPE_LODGING"
    TYPE_HOTEL = "TYPE_HOTEL"
    TYPE_RESORT = "TYPE_RESORT"
    TYPE_MOTEL = "TYPE_MOTEL"
    TYPE_HOSTEL = "TYPE_HOSTEL"
    TYPE_GUESTHOUSE = "TYPE_GUESTHOUSE"
    TYPE_VACATION_RENTAL = "TYPE_VACATION_RENTAL"
    TYPE_GAS_STATION = "TYPE_GAS_STATION"
    TYPE_REST_AREA = "TYPE_REST_AREA"
    TYPE_CASH_MACHINE = "TYPE_CASH_MACHINE"
    TYPE_CAR_RENTAL = "TYPE_CAR_RENTAL"
    TYPE_CAR_REPAIR = "TYPE_CAR_REPAIR"
    TYPE_TAXI_STAND = "TYPE_TAXI_STAND"
    TYPE_TRAVEL_AGENT = "TYPE_TRAVEL_AGENT"
    TYPE_BICYCLE_RENTAL_POINT = "TYPE_BICYCLE_RENTAL_POINT"
    TYPE_ELECTRIC_VEHICLE_CHARGING_STATION = "TYPE_ELECTRIC_VEHICLE_CHARGING_STATION"
    TYPE_SHOPPING = "TYPE_SHOPPING"
    TYPE_GROCERY = "TYPE_GROCERY"
    TYPE_ANTIQUES = "TYPE_ANTIQUES"
    TYPE_APPAREL = "TYPE_APPAREL"
    TYPE_GIFTS = "TYPE_GIFTS"
    TYPE_JEWELRY = "TYPE_JEWELRY"
    TYPE_SPORTING_GOODS = "TYPE_SPORTING_GOODS"
    TYPE_VEHICLE = "TYPE_VEHICLE"
    TYPE_SHOPPING_CENTER = "TYPE_SHOPPING_CENTER"
    TYPE_SUPERMARKET = "TYPE_SUPERMARKET"
    TYPE_FAIRGROUNDS = "TYPE_FAIRGROUNDS"
    TYPE_MARKET = "TYPE_MARKET"
    TYPE_PRODUCE_MARKET = "TYPE_PRODUCE_MARKET"
    TYPE_FARMERS_MARKET = "TYPE_FARMERS_MARKET"
    TYPE_LIQUOR_STORE = "TYPE_LIQUOR_STORE"
    TYPE_SOUVENIR_SHOP = "TYPE_SOUVENIR_SHOP"
    TYPE_INDUSTRIAL = "TYPE_INDUSTRIAL"
    TYPE_CONSTRUCTION = "TYPE_CONSTRUCTION"
    TYPE_BUILDING_MATERIAL = "TYPE_BUILDING_MATERIAL"
    TYPE_SECURITY_PRODUCTS = "TYPE_SECURITY_PRODUCTS"
    TYPE_MECHANICAL = "TYPE_MECHANICAL"
    TYPE_TEXTILE = "TYPE_TEXTILE"
    TYPE_CHEMICAL = "TYPE_CHEMICAL"
    TYPE_METAL = "TYPE_METAL"
    TYPE_TRANSPORTATION = "TYPE_TRANSPORTATION"
    TYPE_FREIGHT = "TYPE_FREIGHT"
    TYPE_AVIATION = "TYPE_AVIATION"
    TYPE_COURIER = "TYPE_COURIER"
    TYPE_MOVING = "TYPE_MOVING"
    TYPE_PACKAGING = "TYPE_PACKAGING"
    TYPE_RAIL = "TYPE_RAIL"
    TYPE_PUBLIC_TRANSIT = "TYPE_PUBLIC_TRANSIT"
    TYPE_WAREHOUSE = "TYPE_WAREHOUSE"
    TYPE_DEFENSE = "TYPE_DEFENSE"
    TYPE_AGRICULTURE = "TYPE_AGRICULTURE"
    TYPE_PLANTATION = "TYPE_PLANTATION"
    TYPE_PLANT_NURSERY = "TYPE_PLANT_NURSERY"
    TYPE_DESIGN = "TYPE_DESIGN"
    TYPE_UTILITIES = "TYPE_UTILITIES"
    TYPE_POWER_PLANT = "TYPE_POWER_PLANT"
    TYPE_SEWAGE_TREATMENT_PLANT = "TYPE_SEWAGE_TREATMENT_PLANT"
    TYPE_WATER_TREATMENT_PLANT = "TYPE_WATER_TREATMENT_PLANT"
    TYPE_SUBSTATION = "TYPE_SUBSTATION"
    TYPE_MANUFACTURING = "TYPE_MANUFACTURING"
    TYPE_BIOTECH = "TYPE_BIOTECH"
    TYPE_MATERIALS = "TYPE_MATERIALS"
    TYPE_MINING = "TYPE_MINING"
    TYPE_QUARRY = "TYPE_QUARRY"
    TYPE_TANNERY = "TYPE_TANNERY"
    TYPE_OIL_REFINERY = "TYPE_OIL_REFINERY"
    TYPE_ADVERTISING_MARKETING = "TYPE_ADVERTISING_MARKETING"
    TYPE_LEGAL = "TYPE_LEGAL"
    TYPE_FAMILY_LAW = "TYPE_FAMILY_LAW"
    TYPE_IP_LAW = "TYPE_IP_LAW"
    TYPE_LABOR_LAW = "TYPE_LABOR_LAW"
    TYPE_PERSONAL_INJURY_LAW = "TYPE_PERSONAL_INJURY_LAW"
    TYPE_CRIMINAL_LAW = "TYPE_CRIMINAL_LAW"
    TYPE_PERSONAL_FINANCE = "TYPE_PERSONAL_FINANCE"
    TYPE_LIFE_INSURANCE = "TYPE_LIFE_INSURANCE"
    TYPE_LENDING = "TYPE_LENDING"
    TYPE_ACCOUNTING = "TYPE_ACCOUNTING"
    TYPE_INVESTING = "TYPE_INVESTING"
    TYPE_BANKING = "TYPE_BANKING"
    TYPE_HEALTH = "TYPE_HEALTH"
    TYPE_HEALTH_EQUIPMENT = "TYPE_HEALTH_EQUIPMENT"
    TYPE_NURSING = "TYPE_NURSING"
    TYPE_HEALTH_INSURANCE = "TYPE_HEALTH_INSURANCE"
    TYPE_HEALTH_FACILITY = "TYPE_HEALTH_FACILITY"
    TYPE_DIAGNOSTIC_CENTER = "TYPE_DIAGNOSTIC_CENTER"
    TYPE_HEALTH_RESOURCES = "TYPE_HEALTH_RESOURCES"
    TYPE_NUTRITION = "TYPE_NUTRITION"
    TYPE_VISION = "TYPE_VISION"
    TYPE_COUNSELING = "TYPE_COUNSELING"
    TYPE_MASSAGE = "TYPE_MASSAGE"
    TYPE_BLOOD_BANK = "TYPE_BLOOD_BANK"
    TYPE_HEARING = "TYPE_HEARING"
    TYPE_HOME_GARDEN = "TYPE_HOME_GARDEN"
    TYPE_INTERIOR_DECOR = "TYPE_INTERIOR_DECOR"
    TYPE_DOMESTIC_SERVICES = "TYPE_DOMESTIC_SERVICES"
    TYPE_APPLIANCES = "TYPE_APPLIANCES"
    TYPE_PEST_CONTROL = "TYPE_PEST_CONTROL"
    TYPE_GARDENING = "TYPE_GARDENING"
    TYPE_ELECTRONICS = "TYPE_ELECTRONICS"
    TYPE_COMPUTER = "TYPE_COMPUTER"
    TYPE_COMPUTER_HARDWARE = "TYPE_COMPUTER_HARDWARE"
    TYPE_COMPUTER_SECURITY = "TYPE_COMPUTER_SECURITY"
    TYPE_COMPUTER_SOFTWARE = "TYPE_COMPUTER_SOFTWARE"
    TYPE_COMPUTER_SUPPORT = "TYPE_COMPUTER_SUPPORT"
    TYPE_AUDIO_DEVICES = "TYPE_AUDIO_DEVICES"
    TYPE_VIDEO_DEVICES = "TYPE_VIDEO_DEVICES"
    TYPE_REAL_ESTATE = "TYPE_REAL_ESTATE"
    TYPE_OFFICE_SERVICES = "TYPE_OFFICE_SERVICES"
    TYPE_ENTERTAINMENT = "TYPE_ENTERTAINMENT"
    TYPE_GAMES = "TYPE_GAMES"
    TYPE_CASINO = "TYPE_CASINO"
    TYPE_LOTTO = "TYPE_LOTTO"
    TYPE_VIDEO = "TYPE_VIDEO"
    TYPE_CLUBS = "TYPE_CLUBS"
    TYPE_DISCOTHEQUE = "TYPE_DISCOTHEQUE"
    TYPE_ANIMATION = "TYPE_ANIMATION"
    TYPE_MODELING = "TYPE_MODELING"
    TYPE_HUMOR = "TYPE_HUMOR"
    TYPE_MOVIES = "TYPE_MOVIES"
    TYPE_MOVIE_RENTAL = "TYPE_MOVIE_RENTAL"
    TYPE_MOVIE_THEATER = "TYPE_MOVIE_THEATER"
    TYPE_MUSIC = "TYPE_MUSIC"
    TYPE_RADIO = "TYPE_RADIO"
    TYPE_TV = "TYPE_TV"
    TYPE_BAR = "TYPE_BAR"
    TYPE_PRINT_MEDIA = "TYPE_PRINT_MEDIA"
    TYPE_ADULT = "TYPE_ADULT"
    TYPE_SEXUAL_SERVICES = "TYPE_SEXUAL_SERVICES"
    TYPE_ANIMALS = "TYPE_ANIMALS"
    TYPE_PETS = "TYPE_PETS"
    TYPE_FISHERY = "TYPE_FISHERY"
    TYPE_ARTS = "TYPE_ARTS"
    TYPE_BOOKS = "TYPE_BOOKS"
    TYPE_PERFORMING_ARTS = "TYPE_PERFORMING_ARTS"
    TYPE_GALLERY = "TYPE_GALLERY"
    TYPE_AUTOMOTIVE = "TYPE_AUTOMOTIVE"
    TYPE_PARTS = "TYPE_PARTS"
    TYPE_AUTO_FINANCE = "TYPE_AUTO_FINANCE"
    TYPE_AUTO_INSURANCE = "TYPE_AUTO_INSURANCE"
    TYPE_RV = "TYPE_RV"
    TYPE_MOTORCYCLES = "TYPE_MOTORCYCLES"
    TYPE_CARS = "TYPE_CARS"
    TYPE_TRUCKS_SUVS = "TYPE_TRUCKS_SUVS"
    TYPE_LICENSING = "TYPE_LICENSING"
    TYPE_MAINTENANCE = "TYPE_MAINTENANCE"
    TYPE_PERSONAL_CARE = "TYPE_PERSONAL_CARE"
    TYPE_BODY_ART = "TYPE_BODY_ART"
    TYPE_COSMETICS = "TYPE_COSMETICS"
    TYPE_FITNESS = "TYPE_FITNESS"
    TYPE_YOGA_CENTER = "TYPE_YOGA_CENTER"
    TYPE_GYM = "TYPE_GYM"
    TYPE_HAIR_CARE = "TYPE_HAIR_CARE"
    TYPE_SPA = "TYPE_SPA"
    TYPE_BEAUTY_SALON = "TYPE_BEAUTY_SALON"
    TYPE_CORPORATE_EVENTS = "TYPE_CORPORATE_EVENTS"
    TYPE_HUMAN_RESOURCES = "TYPE_HUMAN_RESOURCES"
    TYPE_FOOD_AND_DRINK = "TYPE_FOOD_AND_DRINK"
    TYPE_BEVERAGE = "TYPE_BEVERAGE"
    TYPE_RECIPES = "TYPE_RECIPES"
    TYPE_COOKWARE = "TYPE_COOKWARE"
    TYPE_CULINARY = "TYPE_CULINARY"
    TYPE_RETAIL = "TYPE_RETAIL"
    TYPE_RESTAURANT = "TYPE_RESTAURANT"
    TYPE_COFFEE = "TYPE_COFFEE"
    TYPE_BAKERY = "TYPE_BAKERY"
    TYPE_FOOD_CENTER = "TYPE_FOOD_CENTER"
    TYPE_TEA = "TYPE_TEA"
    TYPE_CAFE = "TYPE_CAFE"
    TYPE_WINERY = "TYPE_WINERY"
    TYPE_BREWERY = "TYPE_BREWERY"
    TYPE_FAST_FOOD = "TYPE_FAST_FOOD"
    TYPE_FOOD_DELIVERY = "TYPE_FOOD_DELIVERY"
    TYPE_INTERNET = "TYPE_INTERNET"
    TYPE_WEB_DESIGN = "TYPE_WEB_DESIGN"
    TYPE_WEB_HOSTING = "TYPE_WEB_HOSTING"
    TYPE_WEB_SERVICES = "TYPE_WEB_SERVICES"
    TYPE_LIFESTYLE = "TYPE_LIFESTYLE"
    TYPE_PHOTO_VIDEO = "TYPE_PHOTO_VIDEO"
    TYPE_ACTIVITIES = "TYPE_ACTIVITIES"
    TYPE_BOATING = "TYPE_BOATING"
    TYPE_CYCLING = "TYPE_CYCLING"
    TYPE_EQUESTRIAN = "TYPE_EQUESTRIAN"
    TYPE_FISHING = "TYPE_FISHING"
    TYPE_HIKING = "TYPE_HIKING"
    TYPE_HUNTING = "TYPE_HUNTING"
    TYPE_SWIMMING = "TYPE_SWIMMING"
    TYPE_GOLF = "TYPE_GOLF"
    TYPE_GOLF_COURSE = "TYPE_GOLF_COURSE"
    TYPE_BASEBALL = "TYPE_BASEBALL"
    TYPE_BASKETBALL = "TYPE_BASKETBALL"
    TYPE_HOCKEY = "TYPE_HOCKEY"
    TYPE_MOTOR_SPORTS = "TYPE_MOTOR_SPORTS"
    TYPE_WINTER_SPORTS = "TYPE_WINTER_SPORTS"
    TYPE_FOOTBALL = "TYPE_FOOTBALL"
    TYPE_SOCCER = "TYPE_SOCCER"
    TYPE_ICE_SKATING = "TYPE_ICE_SKATING"
    TYPE_BOXING = "TYPE_BOXING"
    TYPE_CRICKET = "TYPE_CRICKET"
    TYPE_ROWING = "TYPE_ROWING"
    TYPE_RUGBY = "TYPE_RUGBY"
    TYPE_RACQUET_SPORTS = "TYPE_RACQUET_SPORTS"
    TYPE_ROCK_CLIMBING = "TYPE_ROCK_CLIMBING"
    TYPE_REFERENCES = "TYPE_REFERENCES"
    TYPE_MAPS = "TYPE_MAPS"
    TYPE_TIME = "TYPE_TIME"
    TYPE_SCIENTIFIC_EQUIPMENT = "TYPE_SCIENTIFIC_EQUIPMENT"
    TYPE_TELECOMMUNICATIONS = "TYPE_TELECOMMUNICATIONS"
    TYPE_EVENT_VENUE = "TYPE_EVENT_VENUE"
    TYPE_BANQUET_HALL = "TYPE_BANQUET_HALL"
    TYPE_CONFERENCE_HALL = "TYPE_CONFERENCE_HALL"
    TYPE_WEDDING_HALL = "TYPE_WEDDING_HALL"
    TYPE_EXHIBITION_HALL = "TYPE_EXHIBITION_HALL"
    TYPE_COMMUNITY_CENTER = "TYPE_COMMUNITY_CENTER"
    TYPE_AUDITORIUM = "TYPE_AUDITORIUM"
    TYPE_FUNCTION_HALL = "TYPE_FUNCTION_HALL"
    TYPE_CONCERT_HALL = "TYPE_CONCERT_HALL"
    TYPE_AMPHITHEATER = "TYPE_AMPHITHEATER"
    TYPE_LAUNDRY = "TYPE_LAUNDRY"
    TYPE_LAUNDROMAT = "TYPE_LAUNDROMAT"
    TYPE_DRY_CLEANER = "TYPE_DRY_CLEANER"
    TYPE_MORTUARY = "TYPE_MORTUARY"
    TYPE_REPAIR_AND_MAINTENANCE = "TYPE_REPAIR_AND_MAINTENANCE"
    TYPE_GOVERNMENT = "TYPE_GOVERNMENT"
    TYPE_BORDER_CROSSING = "TYPE_BORDER_CROSSING"
    TYPE_CITY_HALL = "TYPE_CITY_HALL"
    TYPE_COURTHOUSE = "TYPE_COURTHOUSE"
    TYPE_EMBASSY = "TYPE_EMBASSY"
    TYPE_LIBRARY = "TYPE_LIBRARY"
    TYPE_PRISON = "TYPE_PRISON"
    TYPE_TAX_OFFICE = "TYPE_TAX_OFFICE"
    TYPE_PROSECUTORS_OFFICE = "TYPE_PROSECUTORS_OFFICE"
    TYPE_CONGRESS = "TYPE_CONGRESS"
    TYPE_TOWN_COUNCIL = "TYPE_TOWN_COUNCIL"
    TYPE_CAPITOL_BUILDING = "TYPE_CAPITOL_BUILDING"
    TYPE_VOTING_FACILITY = "TYPE_VOTING_FACILITY"
    TYPE_CHECKPOINT = "TYPE_CHECKPOINT"
    TYPE_SCHOOL = "TYPE_SCHOOL"
    TYPE_UNIVERSITY = "TYPE_UNIVERSITY"
    TYPE_ORPHANAGE = "TYPE_ORPHANAGE"
    TYPE_KINDERGARTEN = "TYPE_KINDERGARTEN"
    TYPE_DAYCARE = "TYPE_DAYCARE"
    TYPE_ACADEMY = "TYPE_ACADEMY"
    TYPE_TRADE_SCHOOL = "TYPE_TRADE_SCHOOL"
    TYPE_SKILL_INSTRUCTION = "TYPE_SKILL_INSTRUCTION"
    TYPE_EMERGENCY = "TYPE_EMERGENCY"
    TYPE_HOSPITAL = "TYPE_HOSPITAL"
    TYPE_PHARMACY = "TYPE_PHARMACY"
    TYPE_POLICE = "TYPE_POLICE"
    TYPE_FIRE = "TYPE_FIRE"
    TYPE_DOCTOR = "TYPE_DOCTOR"
    TYPE_DENTIST = "TYPE_DENTIST"
    TYPE_VETERINARIAN = "TYPE_VETERINARIAN"
    TYPE_FIRST_AID = "TYPE_FIRST_AID"
    TYPE_CIVIL_DEFENSE = "TYPE_CIVIL_DEFENSE"
    TYPE_TOURIST_DESTINATION = "TYPE_TOURIST_DESTINATION"
    TYPE_ECO_TOURIST_DESTINATION = "TYPE_ECO_TOURIST_DESTINATION"
    TYPE_BIRD_WATCHING = "TYPE_BIRD_WATCHING"
    TYPE_NATURE_RESERVE = "TYPE_NATURE_RESERVE"
    TYPE_MUSEUM = "TYPE_MUSEUM"
    TYPE_VISITOR_CENTER = "TYPE_VISITOR_CENTER"
    TYPE_OBSERVATION_DECK = "TYPE_OBSERVATION_DECK"
    TYPE_OBSERVATORY = "TYPE_OBSERVATORY"
    TYPE_SCENIC_POINT = "TYPE_SCENIC_POINT"
    TYPE_ZOO = "TYPE_ZOO"
    TYPE_AQUARIUM = "TYPE_AQUARIUM"
    TYPE_AMUSEMENT_PARK = "TYPE_AMUSEMENT_PARK"
    TYPE_MONUMENT = "TYPE_MONUMENT"
    TYPE_PALACE = "TYPE_PALACE"
    TYPE_FORT = "TYPE_FORT"
    TYPE_TOWER = "TYPE_TOWER"
    TYPE_LIGHTHOUSE = "TYPE_LIGHTHOUSE"
    TYPE_TEMPLE = "TYPE_TEMPLE"
    TYPE_CHURCH = "TYPE_CHURCH"
    TYPE_GURUDWARA = "TYPE_GURUDWARA"
    TYPE_HINDU_TEMPLE = "TYPE_HINDU_TEMPLE"
    TYPE_MOSQUE = "TYPE_MOSQUE"
    TYPE_SYNAGOGUE = "TYPE_SYNAGOGUE"
    TYPE_BUDDHIST_TEMPLE = "TYPE_BUDDHIST_TEMPLE"
    TYPE_JAIN_TEMPLE = "TYPE_JAIN_TEMPLE"
    TYPE_BAHAI_TEMPLE = "TYPE_BAHAI_TEMPLE"
    TYPE_SHINTO_TEMPLE = "TYPE_SHINTO_TEMPLE"
    TYPE_MORMON_TEMPLE = "TYPE_MORMON_TEMPLE"
    TYPE_SPORTS_COMPLEX = "TYPE_SPORTS_COMPLEX"
    TYPE_STADIUM = "TYPE_STADIUM"
    TYPE_BOWLING = "TYPE_BOWLING"
    TYPE_BADMINTON = "TYPE_BADMINTON"
    TYPE_TENNIS = "TYPE_TENNIS"
    TYPE_TABLE_TENNIS = "TYPE_TABLE_TENNIS"
    TYPE_PARK = "TYPE_PARK"
    TYPE_LOCAL_PARK = "TYPE_LOCAL_PARK"
    TYPE_NATIONAL_PARK = "TYPE_NATIONAL_PARK"
    TYPE_US_NATIONAL_PARK = "TYPE_US_NATIONAL_PARK"
    TYPE_US_NATIONAL_MONUMENT = "TYPE_US_NATIONAL_MONUMENT"
    TYPE_NATIONAL_FOREST = "TYPE_NATIONAL_FOREST"
    TYPE_NATIONAL_GRASSLAND = "TYPE_NATIONAL_GRASSLAND"
    TYPE_NATIONAL_PRESERVE = "TYPE_NATIONAL_PRESERVE"
    TYPE_NATIONAL_RECREATION_AREA = "TYPE_NATIONAL_RECREATION_AREA"
    TYPE_NATIONAL_MONUMENT = "TYPE_NATIONAL_MONUMENT"
    TYPE_NATIONAL_HISTORIC_AREA = "TYPE_NATIONAL_HISTORIC_AREA"
    TYPE_NATIONAL_SCENIC_AREA = "TYPE_NATIONAL_SCENIC_AREA"
    TYPE_NATIONAL_SCENIC_ROADWAY_AREA = "TYPE_NATIONAL_SCENIC_ROADWAY_AREA"
    TYPE_NATIONAL_SCENIC_RIVER_AREA = "TYPE_NATIONAL_SCENIC_RIVER_AREA"
    TYPE_PROVINCIAL_PARK = "TYPE_PROVINCIAL_PARK"
    TYPE_PROVINCIAL_FOREST = "TYPE_PROVINCIAL_FOREST"
    TYPE_CAMPGROUNDS = "TYPE_CAMPGROUNDS"
    TYPE_WILDERNESS_AREA = "TYPE_WILDERNESS_AREA"
    TYPE_WILDLIFE_AREA = "TYPE_WILDLIFE_AREA"
    TYPE_BOTANICAL_GARDEN = "TYPE_BOTANICAL_GARDEN"
    TYPE_GARDEN = "TYPE_GARDEN"
    TYPE_ARBORETUM = "TYPE_ARBORETUM"
    TYPE_MARINE_PROTECTED_AREA = "TYPE_MARINE_PROTECTED_AREA"
    TYPE_AIRPORT = "TYPE_AIRPORT"
    TYPE_TARMAC = "TYPE_TARMAC"
    TYPE_HELIPORT = "TYPE_HELIPORT"
    TYPE_SEAPLANE_BASE = "TYPE_SEAPLANE_BASE"
    TYPE_MILITARY_AIRBASE = "TYPE_MILITARY_AIRBASE"
    TYPE_CEMETERY = "TYPE_CEMETERY"
    TYPE_MILITARY = "TYPE_MILITARY"
    TYPE_ENCLOSED_TRAFFIC_AREA = "TYPE_ENCLOSED_TRAFFIC_AREA"
    TYPE_PARKING = "TYPE_PARKING"
    TYPE_OFF_ROAD_AREA = "TYPE_OFF_ROAD_AREA"
    TYPE_POST_OFFICE = "TYPE_POST_OFFICE"
    TYPE_HOUSING_DEVELOPMENT = "TYPE_HOUSING_DEVELOPMENT"
    TYPE_BRIDGE = "TYPE_BRIDGE"
    TYPE_ARCHAEOLOGICAL = "TYPE_ARCHAEOLOGICAL"
    TYPE_HISTORICAL = "TYPE_HISTORICAL"
    TYPE_RUINS = "TYPE_RUINS"
    TYPE_TUNNEL = "TYPE_TUNNEL"
    TYPE_RESIDENTIAL_DWELLING = "TYPE_RESIDENTIAL_DWELLING"
    TYPE_DETACHED_DWELLING = "TYPE_DETACHED_DWELLING"
    TYPE_ATTACHED_DWELLING = "TYPE_ATTACHED_DWELLING"
    TYPE_APARTMENT = "TYPE_APARTMENT"
    TYPE_GATED_COMMUNITY = "TYPE_GATED_COMMUNITY"
    TYPE_RETIREMENT_HOME = "TYPE_RETIREMENT_HOME"
    TYPE_TOLL_BOOTH = "TYPE_TOLL_BOOTH"
    TYPE_CULTURAL = "TYPE_CULTURAL"
    TYPE_CULTURAL_CENTER = "TYPE_CULTURAL_CENTER"
    TYPE_OVERPASS = "TYPE_OVERPASS"
    TYPE_REST_ROOM = "TYPE_REST_ROOM"
    TYPE_PUBLIC_PHONE = "TYPE_PUBLIC_PHONE"
    TYPE_PHONE_BOOTH = "TYPE_PHONE_BOOTH"
    TYPE_MANNED_PCO = "TYPE_MANNED_PCO"
    TYPE_RESEARCH_INSTITUTE = "TYPE_RESEARCH_INSTITUTE"
    TYPE_NON_GOVERNMENTAL_ORGANIZATION = "TYPE_NON_GOVERNMENTAL_ORGANIZATION"
    TYPE_OFFICE_PARK = "TYPE_OFFICE_PARK"
    TYPE_MEDITATION_CENTER = "TYPE_MEDITATION_CENTER"
    TYPE_RELIGIOUS = "TYPE_RELIGIOUS"
    TYPE_MONASTERY = "TYPE_MONASTERY"
    TYPE_ASHRAM = "TYPE_ASHRAM"
    TYPE_PAGODA = "TYPE_PAGODA"
    TYPE_MISSION = "TYPE_MISSION"
    TYPE_PILGRIM_DESTINATION = "TYPE_PILGRIM_DESTINATION"
    TYPE_SOCIAL_SERVICE = "TYPE_SOCIAL_SERVICE"
    TYPE_RANGER_STATION = "TYPE_RANGER_STATION"
    TYPE_TRANSIT_STATION = "TYPE_TRANSIT_STATION"
    TYPE_BUS_STATION = "TYPE_BUS_STATION"
    TYPE_TRAMWAY_STATION = "TYPE_TRAMWAY_STATION"
    TYPE_TRAIN_STATION = "TYPE_TRAIN_STATION"
    TYPE_SUBWAY_STATION = "TYPE_SUBWAY_STATION"
    TYPE_FERRY_TERMINAL = "TYPE_FERRY_TERMINAL"
    TYPE_CABLE_CAR_STATION = "TYPE_CABLE_CAR_STATION"
    TYPE_GONDOLA_LIFT_STATION = "TYPE_GONDOLA_LIFT_STATION"
    TYPE_FUNICULAR_STATION = "TYPE_FUNICULAR_STATION"
    TYPE_HORSE_CARRIAGE_STATION = "TYPE_HORSE_CARRIAGE_STATION"
    TYPE_MONORAIL_STATION = "TYPE_MONORAIL_STATION"
    TYPE_SEAPORT = "TYPE_SEAPORT"
    TYPE_NATURAL_FEATURE = "TYPE_NATURAL_FEATURE"
    TYPE_ELEVATED = "TYPE_ELEVATED"
    TYPE_PEAK = "TYPE_PEAK"

    def visit(
        self,
        type_any: typing.Callable[[], T_Result],
        type_undefined: typing.Callable[[], T_Result],
        type_deprecated_aviation: typing.Callable[[], T_Result],
        type_business: typing.Callable[[], T_Result],
        type_travel_service: typing.Callable[[], T_Result],
        type_lodging: typing.Callable[[], T_Result],
        type_hotel: typing.Callable[[], T_Result],
        type_resort: typing.Callable[[], T_Result],
        type_motel: typing.Callable[[], T_Result],
        type_hostel: typing.Callable[[], T_Result],
        type_guesthouse: typing.Callable[[], T_Result],
        type_vacation_rental: typing.Callable[[], T_Result],
        type_gas_station: typing.Callable[[], T_Result],
        type_rest_area: typing.Callable[[], T_Result],
        type_cash_machine: typing.Callable[[], T_Result],
        type_car_rental: typing.Callable[[], T_Result],
        type_car_repair: typing.Callable[[], T_Result],
        type_taxi_stand: typing.Callable[[], T_Result],
        type_travel_agent: typing.Callable[[], T_Result],
        type_bicycle_rental_point: typing.Callable[[], T_Result],
        type_electric_vehicle_charging_station: typing.Callable[[], T_Result],
        type_shopping: typing.Callable[[], T_Result],
        type_grocery: typing.Callable[[], T_Result],
        type_antiques: typing.Callable[[], T_Result],
        type_apparel: typing.Callable[[], T_Result],
        type_gifts: typing.Callable[[], T_Result],
        type_jewelry: typing.Callable[[], T_Result],
        type_sporting_goods: typing.Callable[[], T_Result],
        type_vehicle: typing.Callable[[], T_Result],
        type_shopping_center: typing.Callable[[], T_Result],
        type_supermarket: typing.Callable[[], T_Result],
        type_fairgrounds: typing.Callable[[], T_Result],
        type_market: typing.Callable[[], T_Result],
        type_produce_market: typing.Callable[[], T_Result],
        type_farmers_market: typing.Callable[[], T_Result],
        type_liquor_store: typing.Callable[[], T_Result],
        type_souvenir_shop: typing.Callable[[], T_Result],
        type_industrial: typing.Callable[[], T_Result],
        type_construction: typing.Callable[[], T_Result],
        type_building_material: typing.Callable[[], T_Result],
        type_security_products: typing.Callable[[], T_Result],
        type_mechanical: typing.Callable[[], T_Result],
        type_textile: typing.Callable[[], T_Result],
        type_chemical: typing.Callable[[], T_Result],
        type_metal: typing.Callable[[], T_Result],
        type_transportation: typing.Callable[[], T_Result],
        type_freight: typing.Callable[[], T_Result],
        type_aviation: typing.Callable[[], T_Result],
        type_courier: typing.Callable[[], T_Result],
        type_moving: typing.Callable[[], T_Result],
        type_packaging: typing.Callable[[], T_Result],
        type_rail: typing.Callable[[], T_Result],
        type_public_transit: typing.Callable[[], T_Result],
        type_warehouse: typing.Callable[[], T_Result],
        type_defense: typing.Callable[[], T_Result],
        type_agriculture: typing.Callable[[], T_Result],
        type_plantation: typing.Callable[[], T_Result],
        type_plant_nursery: typing.Callable[[], T_Result],
        type_design: typing.Callable[[], T_Result],
        type_utilities: typing.Callable[[], T_Result],
        type_power_plant: typing.Callable[[], T_Result],
        type_sewage_treatment_plant: typing.Callable[[], T_Result],
        type_water_treatment_plant: typing.Callable[[], T_Result],
        type_substation: typing.Callable[[], T_Result],
        type_manufacturing: typing.Callable[[], T_Result],
        type_biotech: typing.Callable[[], T_Result],
        type_materials: typing.Callable[[], T_Result],
        type_mining: typing.Callable[[], T_Result],
        type_quarry: typing.Callable[[], T_Result],
        type_tannery: typing.Callable[[], T_Result],
        type_oil_refinery: typing.Callable[[], T_Result],
        type_advertising_marketing: typing.Callable[[], T_Result],
        type_legal: typing.Callable[[], T_Result],
        type_family_law: typing.Callable[[], T_Result],
        type_ip_law: typing.Callable[[], T_Result],
        type_labor_law: typing.Callable[[], T_Result],
        type_personal_injury_law: typing.Callable[[], T_Result],
        type_criminal_law: typing.Callable[[], T_Result],
        type_personal_finance: typing.Callable[[], T_Result],
        type_life_insurance: typing.Callable[[], T_Result],
        type_lending: typing.Callable[[], T_Result],
        type_accounting: typing.Callable[[], T_Result],
        type_investing: typing.Callable[[], T_Result],
        type_banking: typing.Callable[[], T_Result],
        type_health: typing.Callable[[], T_Result],
        type_health_equipment: typing.Callable[[], T_Result],
        type_nursing: typing.Callable[[], T_Result],
        type_health_insurance: typing.Callable[[], T_Result],
        type_health_facility: typing.Callable[[], T_Result],
        type_diagnostic_center: typing.Callable[[], T_Result],
        type_health_resources: typing.Callable[[], T_Result],
        type_nutrition: typing.Callable[[], T_Result],
        type_vision: typing.Callable[[], T_Result],
        type_counseling: typing.Callable[[], T_Result],
        type_massage: typing.Callable[[], T_Result],
        type_blood_bank: typing.Callable[[], T_Result],
        type_hearing: typing.Callable[[], T_Result],
        type_home_garden: typing.Callable[[], T_Result],
        type_interior_decor: typing.Callable[[], T_Result],
        type_domestic_services: typing.Callable[[], T_Result],
        type_appliances: typing.Callable[[], T_Result],
        type_pest_control: typing.Callable[[], T_Result],
        type_gardening: typing.Callable[[], T_Result],
        type_electronics: typing.Callable[[], T_Result],
        type_computer: typing.Callable[[], T_Result],
        type_computer_hardware: typing.Callable[[], T_Result],
        type_computer_security: typing.Callable[[], T_Result],
        type_computer_software: typing.Callable[[], T_Result],
        type_computer_support: typing.Callable[[], T_Result],
        type_audio_devices: typing.Callable[[], T_Result],
        type_video_devices: typing.Callable[[], T_Result],
        type_real_estate: typing.Callable[[], T_Result],
        type_office_services: typing.Callable[[], T_Result],
        type_entertainment: typing.Callable[[], T_Result],
        type_games: typing.Callable[[], T_Result],
        type_casino: typing.Callable[[], T_Result],
        type_lotto: typing.Callable[[], T_Result],
        type_video: typing.Callable[[], T_Result],
        type_clubs: typing.Callable[[], T_Result],
        type_discotheque: typing.Callable[[], T_Result],
        type_animation: typing.Callable[[], T_Result],
        type_modeling: typing.Callable[[], T_Result],
        type_humor: typing.Callable[[], T_Result],
        type_movies: typing.Callable[[], T_Result],
        type_movie_rental: typing.Callable[[], T_Result],
        type_movie_theater: typing.Callable[[], T_Result],
        type_music: typing.Callable[[], T_Result],
        type_radio: typing.Callable[[], T_Result],
        type_tv: typing.Callable[[], T_Result],
        type_bar: typing.Callable[[], T_Result],
        type_print_media: typing.Callable[[], T_Result],
        type_adult: typing.Callable[[], T_Result],
        type_sexual_services: typing.Callable[[], T_Result],
        type_animals: typing.Callable[[], T_Result],
        type_pets: typing.Callable[[], T_Result],
        type_fishery: typing.Callable[[], T_Result],
        type_arts: typing.Callable[[], T_Result],
        type_books: typing.Callable[[], T_Result],
        type_performing_arts: typing.Callable[[], T_Result],
        type_gallery: typing.Callable[[], T_Result],
        type_automotive: typing.Callable[[], T_Result],
        type_parts: typing.Callable[[], T_Result],
        type_auto_finance: typing.Callable[[], T_Result],
        type_auto_insurance: typing.Callable[[], T_Result],
        type_rv: typing.Callable[[], T_Result],
        type_motorcycles: typing.Callable[[], T_Result],
        type_cars: typing.Callable[[], T_Result],
        type_trucks_suvs: typing.Callable[[], T_Result],
        type_licensing: typing.Callable[[], T_Result],
        type_maintenance: typing.Callable[[], T_Result],
        type_personal_care: typing.Callable[[], T_Result],
        type_body_art: typing.Callable[[], T_Result],
        type_cosmetics: typing.Callable[[], T_Result],
        type_fitness: typing.Callable[[], T_Result],
        type_yoga_center: typing.Callable[[], T_Result],
        type_gym: typing.Callable[[], T_Result],
        type_hair_care: typing.Callable[[], T_Result],
        type_spa: typing.Callable[[], T_Result],
        type_beauty_salon: typing.Callable[[], T_Result],
        type_corporate_events: typing.Callable[[], T_Result],
        type_human_resources: typing.Callable[[], T_Result],
        type_food_and_drink: typing.Callable[[], T_Result],
        type_beverage: typing.Callable[[], T_Result],
        type_recipes: typing.Callable[[], T_Result],
        type_cookware: typing.Callable[[], T_Result],
        type_culinary: typing.Callable[[], T_Result],
        type_retail: typing.Callable[[], T_Result],
        type_restaurant: typing.Callable[[], T_Result],
        type_coffee: typing.Callable[[], T_Result],
        type_bakery: typing.Callable[[], T_Result],
        type_food_center: typing.Callable[[], T_Result],
        type_tea: typing.Callable[[], T_Result],
        type_cafe: typing.Callable[[], T_Result],
        type_winery: typing.Callable[[], T_Result],
        type_brewery: typing.Callable[[], T_Result],
        type_fast_food: typing.Callable[[], T_Result],
        type_food_delivery: typing.Callable[[], T_Result],
        type_internet: typing.Callable[[], T_Result],
        type_web_design: typing.Callable[[], T_Result],
        type_web_hosting: typing.Callable[[], T_Result],
        type_web_services: typing.Callable[[], T_Result],
        type_lifestyle: typing.Callable[[], T_Result],
        type_photo_video: typing.Callable[[], T_Result],
        type_activities: typing.Callable[[], T_Result],
        type_boating: typing.Callable[[], T_Result],
        type_cycling: typing.Callable[[], T_Result],
        type_equestrian: typing.Callable[[], T_Result],
        type_fishing: typing.Callable[[], T_Result],
        type_hiking: typing.Callable[[], T_Result],
        type_hunting: typing.Callable[[], T_Result],
        type_swimming: typing.Callable[[], T_Result],
        type_golf: typing.Callable[[], T_Result],
        type_golf_course: typing.Callable[[], T_Result],
        type_baseball: typing.Callable[[], T_Result],
        type_basketball: typing.Callable[[], T_Result],
        type_hockey: typing.Callable[[], T_Result],
        type_motor_sports: typing.Callable[[], T_Result],
        type_winter_sports: typing.Callable[[], T_Result],
        type_football: typing.Callable[[], T_Result],
        type_soccer: typing.Callable[[], T_Result],
        type_ice_skating: typing.Callable[[], T_Result],
        type_boxing: typing.Callable[[], T_Result],
        type_cricket: typing.Callable[[], T_Result],
        type_rowing: typing.Callable[[], T_Result],
        type_rugby: typing.Callable[[], T_Result],
        type_racquet_sports: typing.Callable[[], T_Result],
        type_rock_climbing: typing.Callable[[], T_Result],
        type_references: typing.Callable[[], T_Result],
        type_maps: typing.Callable[[], T_Result],
        type_time: typing.Callable[[], T_Result],
        type_scientific_equipment: typing.Callable[[], T_Result],
        type_telecommunications: typing.Callable[[], T_Result],
        type_event_venue: typing.Callable[[], T_Result],
        type_banquet_hall: typing.Callable[[], T_Result],
        type_conference_hall: typing.Callable[[], T_Result],
        type_wedding_hall: typing.Callable[[], T_Result],
        type_exhibition_hall: typing.Callable[[], T_Result],
        type_community_center: typing.Callable[[], T_Result],
        type_auditorium: typing.Callable[[], T_Result],
        type_function_hall: typing.Callable[[], T_Result],
        type_concert_hall: typing.Callable[[], T_Result],
        type_amphitheater: typing.Callable[[], T_Result],
        type_laundry: typing.Callable[[], T_Result],
        type_laundromat: typing.Callable[[], T_Result],
        type_dry_cleaner: typing.Callable[[], T_Result],
        type_mortuary: typing.Callable[[], T_Result],
        type_repair_and_maintenance: typing.Callable[[], T_Result],
        type_government: typing.Callable[[], T_Result],
        type_border_crossing: typing.Callable[[], T_Result],
        type_city_hall: typing.Callable[[], T_Result],
        type_courthouse: typing.Callable[[], T_Result],
        type_embassy: typing.Callable[[], T_Result],
        type_library: typing.Callable[[], T_Result],
        type_prison: typing.Callable[[], T_Result],
        type_tax_office: typing.Callable[[], T_Result],
        type_prosecutors_office: typing.Callable[[], T_Result],
        type_congress: typing.Callable[[], T_Result],
        type_town_council: typing.Callable[[], T_Result],
        type_capitol_building: typing.Callable[[], T_Result],
        type_voting_facility: typing.Callable[[], T_Result],
        type_checkpoint: typing.Callable[[], T_Result],
        type_school: typing.Callable[[], T_Result],
        type_university: typing.Callable[[], T_Result],
        type_orphanage: typing.Callable[[], T_Result],
        type_kindergarten: typing.Callable[[], T_Result],
        type_daycare: typing.Callable[[], T_Result],
        type_academy: typing.Callable[[], T_Result],
        type_trade_school: typing.Callable[[], T_Result],
        type_skill_instruction: typing.Callable[[], T_Result],
        type_emergency: typing.Callable[[], T_Result],
        type_hospital: typing.Callable[[], T_Result],
        type_pharmacy: typing.Callable[[], T_Result],
        type_police: typing.Callable[[], T_Result],
        type_fire: typing.Callable[[], T_Result],
        type_doctor: typing.Callable[[], T_Result],
        type_dentist: typing.Callable[[], T_Result],
        type_veterinarian: typing.Callable[[], T_Result],
        type_first_aid: typing.Callable[[], T_Result],
        type_civil_defense: typing.Callable[[], T_Result],
        type_tourist_destination: typing.Callable[[], T_Result],
        type_eco_tourist_destination: typing.Callable[[], T_Result],
        type_bird_watching: typing.Callable[[], T_Result],
        type_nature_reserve: typing.Callable[[], T_Result],
        type_museum: typing.Callable[[], T_Result],
        type_visitor_center: typing.Callable[[], T_Result],
        type_observation_deck: typing.Callable[[], T_Result],
        type_observatory: typing.Callable[[], T_Result],
        type_scenic_point: typing.Callable[[], T_Result],
        type_zoo: typing.Callable[[], T_Result],
        type_aquarium: typing.Callable[[], T_Result],
        type_amusement_park: typing.Callable[[], T_Result],
        type_monument: typing.Callable[[], T_Result],
        type_palace: typing.Callable[[], T_Result],
        type_fort: typing.Callable[[], T_Result],
        type_tower: typing.Callable[[], T_Result],
        type_lighthouse: typing.Callable[[], T_Result],
        type_temple: typing.Callable[[], T_Result],
        type_church: typing.Callable[[], T_Result],
        type_gurudwara: typing.Callable[[], T_Result],
        type_hindu_temple: typing.Callable[[], T_Result],
        type_mosque: typing.Callable[[], T_Result],
        type_synagogue: typing.Callable[[], T_Result],
        type_buddhist_temple: typing.Callable[[], T_Result],
        type_jain_temple: typing.Callable[[], T_Result],
        type_bahai_temple: typing.Callable[[], T_Result],
        type_shinto_temple: typing.Callable[[], T_Result],
        type_mormon_temple: typing.Callable[[], T_Result],
        type_sports_complex: typing.Callable[[], T_Result],
        type_stadium: typing.Callable[[], T_Result],
        type_bowling: typing.Callable[[], T_Result],
        type_badminton: typing.Callable[[], T_Result],
        type_tennis: typing.Callable[[], T_Result],
        type_table_tennis: typing.Callable[[], T_Result],
        type_park: typing.Callable[[], T_Result],
        type_local_park: typing.Callable[[], T_Result],
        type_national_park: typing.Callable[[], T_Result],
        type_us_national_park: typing.Callable[[], T_Result],
        type_us_national_monument: typing.Callable[[], T_Result],
        type_national_forest: typing.Callable[[], T_Result],
        type_national_grassland: typing.Callable[[], T_Result],
        type_national_preserve: typing.Callable[[], T_Result],
        type_national_recreation_area: typing.Callable[[], T_Result],
        type_national_monument: typing.Callable[[], T_Result],
        type_national_historic_area: typing.Callable[[], T_Result],
        type_national_scenic_area: typing.Callable[[], T_Result],
        type_national_scenic_roadway_area: typing.Callable[[], T_Result],
        type_national_scenic_river_area: typing.Callable[[], T_Result],
        type_provincial_park: typing.Callable[[], T_Result],
        type_provincial_forest: typing.Callable[[], T_Result],
        type_campgrounds: typing.Callable[[], T_Result],
        type_wilderness_area: typing.Callable[[], T_Result],
        type_wildlife_area: typing.Callable[[], T_Result],
        type_botanical_garden: typing.Callable[[], T_Result],
        type_garden: typing.Callable[[], T_Result],
        type_arboretum: typing.Callable[[], T_Result],
        type_marine_protected_area: typing.Callable[[], T_Result],
        type_airport: typing.Callable[[], T_Result],
        type_tarmac: typing.Callable[[], T_Result],
        type_heliport: typing.Callable[[], T_Result],
        type_seaplane_base: typing.Callable[[], T_Result],
        type_military_airbase: typing.Callable[[], T_Result],
        type_cemetery: typing.Callable[[], T_Result],
        type_military: typing.Callable[[], T_Result],
        type_enclosed_traffic_area: typing.Callable[[], T_Result],
        type_parking: typing.Callable[[], T_Result],
        type_off_road_area: typing.Callable[[], T_Result],
        type_post_office: typing.Callable[[], T_Result],
        type_housing_development: typing.Callable[[], T_Result],
        type_bridge: typing.Callable[[], T_Result],
        type_archaeological: typing.Callable[[], T_Result],
        type_historical: typing.Callable[[], T_Result],
        type_ruins: typing.Callable[[], T_Result],
        type_tunnel: typing.Callable[[], T_Result],
        type_residential_dwelling: typing.Callable[[], T_Result],
        type_detached_dwelling: typing.Callable[[], T_Result],
        type_attached_dwelling: typing.Callable[[], T_Result],
        type_apartment: typing.Callable[[], T_Result],
        type_gated_community: typing.Callable[[], T_Result],
        type_retirement_home: typing.Callable[[], T_Result],
        type_toll_booth: typing.Callable[[], T_Result],
        type_cultural: typing.Callable[[], T_Result],
        type_cultural_center: typing.Callable[[], T_Result],
        type_overpass: typing.Callable[[], T_Result],
        type_rest_room: typing.Callable[[], T_Result],
        type_public_phone: typing.Callable[[], T_Result],
        type_phone_booth: typing.Callable[[], T_Result],
        type_manned_pco: typing.Callable[[], T_Result],
        type_research_institute: typing.Callable[[], T_Result],
        type_non_governmental_organization: typing.Callable[[], T_Result],
        type_office_park: typing.Callable[[], T_Result],
        type_meditation_center: typing.Callable[[], T_Result],
        type_religious: typing.Callable[[], T_Result],
        type_monastery: typing.Callable[[], T_Result],
        type_ashram: typing.Callable[[], T_Result],
        type_pagoda: typing.Callable[[], T_Result],
        type_mission: typing.Callable[[], T_Result],
        type_pilgrim_destination: typing.Callable[[], T_Result],
        type_social_service: typing.Callable[[], T_Result],
        type_ranger_station: typing.Callable[[], T_Result],
        type_transit_station: typing.Callable[[], T_Result],
        type_bus_station: typing.Callable[[], T_Result],
        type_tramway_station: typing.Callable[[], T_Result],
        type_train_station: typing.Callable[[], T_Result],
        type_subway_station: typing.Callable[[], T_Result],
        type_ferry_terminal: typing.Callable[[], T_Result],
        type_cable_car_station: typing.Callable[[], T_Result],
        type_gondola_lift_station: typing.Callable[[], T_Result],
        type_funicular_station: typing.Callable[[], T_Result],
        type_horse_carriage_station: typing.Callable[[], T_Result],
        type_monorail_station: typing.Callable[[], T_Result],
        type_seaport: typing.Callable[[], T_Result],
        type_natural_feature: typing.Callable[[], T_Result],
        type_elevated: typing.Callable[[], T_Result],
        type_peak: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreEstablishmentProtoType.TYPE_ANY:
            return type_any()
        if self is GeostoreEstablishmentProtoType.TYPE_UNDEFINED:
            return type_undefined()
        if self is GeostoreEstablishmentProtoType.TYPE_DEPRECATED_AVIATION:
            return type_deprecated_aviation()
        if self is GeostoreEstablishmentProtoType.TYPE_BUSINESS:
            return type_business()
        if self is GeostoreEstablishmentProtoType.TYPE_TRAVEL_SERVICE:
            return type_travel_service()
        if self is GeostoreEstablishmentProtoType.TYPE_LODGING:
            return type_lodging()
        if self is GeostoreEstablishmentProtoType.TYPE_HOTEL:
            return type_hotel()
        if self is GeostoreEstablishmentProtoType.TYPE_RESORT:
            return type_resort()
        if self is GeostoreEstablishmentProtoType.TYPE_MOTEL:
            return type_motel()
        if self is GeostoreEstablishmentProtoType.TYPE_HOSTEL:
            return type_hostel()
        if self is GeostoreEstablishmentProtoType.TYPE_GUESTHOUSE:
            return type_guesthouse()
        if self is GeostoreEstablishmentProtoType.TYPE_VACATION_RENTAL:
            return type_vacation_rental()
        if self is GeostoreEstablishmentProtoType.TYPE_GAS_STATION:
            return type_gas_station()
        if self is GeostoreEstablishmentProtoType.TYPE_REST_AREA:
            return type_rest_area()
        if self is GeostoreEstablishmentProtoType.TYPE_CASH_MACHINE:
            return type_cash_machine()
        if self is GeostoreEstablishmentProtoType.TYPE_CAR_RENTAL:
            return type_car_rental()
        if self is GeostoreEstablishmentProtoType.TYPE_CAR_REPAIR:
            return type_car_repair()
        if self is GeostoreEstablishmentProtoType.TYPE_TAXI_STAND:
            return type_taxi_stand()
        if self is GeostoreEstablishmentProtoType.TYPE_TRAVEL_AGENT:
            return type_travel_agent()
        if self is GeostoreEstablishmentProtoType.TYPE_BICYCLE_RENTAL_POINT:
            return type_bicycle_rental_point()
        if self is GeostoreEstablishmentProtoType.TYPE_ELECTRIC_VEHICLE_CHARGING_STATION:
            return type_electric_vehicle_charging_station()
        if self is GeostoreEstablishmentProtoType.TYPE_SHOPPING:
            return type_shopping()
        if self is GeostoreEstablishmentProtoType.TYPE_GROCERY:
            return type_grocery()
        if self is GeostoreEstablishmentProtoType.TYPE_ANTIQUES:
            return type_antiques()
        if self is GeostoreEstablishmentProtoType.TYPE_APPAREL:
            return type_apparel()
        if self is GeostoreEstablishmentProtoType.TYPE_GIFTS:
            return type_gifts()
        if self is GeostoreEstablishmentProtoType.TYPE_JEWELRY:
            return type_jewelry()
        if self is GeostoreEstablishmentProtoType.TYPE_SPORTING_GOODS:
            return type_sporting_goods()
        if self is GeostoreEstablishmentProtoType.TYPE_VEHICLE:
            return type_vehicle()
        if self is GeostoreEstablishmentProtoType.TYPE_SHOPPING_CENTER:
            return type_shopping_center()
        if self is GeostoreEstablishmentProtoType.TYPE_SUPERMARKET:
            return type_supermarket()
        if self is GeostoreEstablishmentProtoType.TYPE_FAIRGROUNDS:
            return type_fairgrounds()
        if self is GeostoreEstablishmentProtoType.TYPE_MARKET:
            return type_market()
        if self is GeostoreEstablishmentProtoType.TYPE_PRODUCE_MARKET:
            return type_produce_market()
        if self is GeostoreEstablishmentProtoType.TYPE_FARMERS_MARKET:
            return type_farmers_market()
        if self is GeostoreEstablishmentProtoType.TYPE_LIQUOR_STORE:
            return type_liquor_store()
        if self is GeostoreEstablishmentProtoType.TYPE_SOUVENIR_SHOP:
            return type_souvenir_shop()
        if self is GeostoreEstablishmentProtoType.TYPE_INDUSTRIAL:
            return type_industrial()
        if self is GeostoreEstablishmentProtoType.TYPE_CONSTRUCTION:
            return type_construction()
        if self is GeostoreEstablishmentProtoType.TYPE_BUILDING_MATERIAL:
            return type_building_material()
        if self is GeostoreEstablishmentProtoType.TYPE_SECURITY_PRODUCTS:
            return type_security_products()
        if self is GeostoreEstablishmentProtoType.TYPE_MECHANICAL:
            return type_mechanical()
        if self is GeostoreEstablishmentProtoType.TYPE_TEXTILE:
            return type_textile()
        if self is GeostoreEstablishmentProtoType.TYPE_CHEMICAL:
            return type_chemical()
        if self is GeostoreEstablishmentProtoType.TYPE_METAL:
            return type_metal()
        if self is GeostoreEstablishmentProtoType.TYPE_TRANSPORTATION:
            return type_transportation()
        if self is GeostoreEstablishmentProtoType.TYPE_FREIGHT:
            return type_freight()
        if self is GeostoreEstablishmentProtoType.TYPE_AVIATION:
            return type_aviation()
        if self is GeostoreEstablishmentProtoType.TYPE_COURIER:
            return type_courier()
        if self is GeostoreEstablishmentProtoType.TYPE_MOVING:
            return type_moving()
        if self is GeostoreEstablishmentProtoType.TYPE_PACKAGING:
            return type_packaging()
        if self is GeostoreEstablishmentProtoType.TYPE_RAIL:
            return type_rail()
        if self is GeostoreEstablishmentProtoType.TYPE_PUBLIC_TRANSIT:
            return type_public_transit()
        if self is GeostoreEstablishmentProtoType.TYPE_WAREHOUSE:
            return type_warehouse()
        if self is GeostoreEstablishmentProtoType.TYPE_DEFENSE:
            return type_defense()
        if self is GeostoreEstablishmentProtoType.TYPE_AGRICULTURE:
            return type_agriculture()
        if self is GeostoreEstablishmentProtoType.TYPE_PLANTATION:
            return type_plantation()
        if self is GeostoreEstablishmentProtoType.TYPE_PLANT_NURSERY:
            return type_plant_nursery()
        if self is GeostoreEstablishmentProtoType.TYPE_DESIGN:
            return type_design()
        if self is GeostoreEstablishmentProtoType.TYPE_UTILITIES:
            return type_utilities()
        if self is GeostoreEstablishmentProtoType.TYPE_POWER_PLANT:
            return type_power_plant()
        if self is GeostoreEstablishmentProtoType.TYPE_SEWAGE_TREATMENT_PLANT:
            return type_sewage_treatment_plant()
        if self is GeostoreEstablishmentProtoType.TYPE_WATER_TREATMENT_PLANT:
            return type_water_treatment_plant()
        if self is GeostoreEstablishmentProtoType.TYPE_SUBSTATION:
            return type_substation()
        if self is GeostoreEstablishmentProtoType.TYPE_MANUFACTURING:
            return type_manufacturing()
        if self is GeostoreEstablishmentProtoType.TYPE_BIOTECH:
            return type_biotech()
        if self is GeostoreEstablishmentProtoType.TYPE_MATERIALS:
            return type_materials()
        if self is GeostoreEstablishmentProtoType.TYPE_MINING:
            return type_mining()
        if self is GeostoreEstablishmentProtoType.TYPE_QUARRY:
            return type_quarry()
        if self is GeostoreEstablishmentProtoType.TYPE_TANNERY:
            return type_tannery()
        if self is GeostoreEstablishmentProtoType.TYPE_OIL_REFINERY:
            return type_oil_refinery()
        if self is GeostoreEstablishmentProtoType.TYPE_ADVERTISING_MARKETING:
            return type_advertising_marketing()
        if self is GeostoreEstablishmentProtoType.TYPE_LEGAL:
            return type_legal()
        if self is GeostoreEstablishmentProtoType.TYPE_FAMILY_LAW:
            return type_family_law()
        if self is GeostoreEstablishmentProtoType.TYPE_IP_LAW:
            return type_ip_law()
        if self is GeostoreEstablishmentProtoType.TYPE_LABOR_LAW:
            return type_labor_law()
        if self is GeostoreEstablishmentProtoType.TYPE_PERSONAL_INJURY_LAW:
            return type_personal_injury_law()
        if self is GeostoreEstablishmentProtoType.TYPE_CRIMINAL_LAW:
            return type_criminal_law()
        if self is GeostoreEstablishmentProtoType.TYPE_PERSONAL_FINANCE:
            return type_personal_finance()
        if self is GeostoreEstablishmentProtoType.TYPE_LIFE_INSURANCE:
            return type_life_insurance()
        if self is GeostoreEstablishmentProtoType.TYPE_LENDING:
            return type_lending()
        if self is GeostoreEstablishmentProtoType.TYPE_ACCOUNTING:
            return type_accounting()
        if self is GeostoreEstablishmentProtoType.TYPE_INVESTING:
            return type_investing()
        if self is GeostoreEstablishmentProtoType.TYPE_BANKING:
            return type_banking()
        if self is GeostoreEstablishmentProtoType.TYPE_HEALTH:
            return type_health()
        if self is GeostoreEstablishmentProtoType.TYPE_HEALTH_EQUIPMENT:
            return type_health_equipment()
        if self is GeostoreEstablishmentProtoType.TYPE_NURSING:
            return type_nursing()
        if self is GeostoreEstablishmentProtoType.TYPE_HEALTH_INSURANCE:
            return type_health_insurance()
        if self is GeostoreEstablishmentProtoType.TYPE_HEALTH_FACILITY:
            return type_health_facility()
        if self is GeostoreEstablishmentProtoType.TYPE_DIAGNOSTIC_CENTER:
            return type_diagnostic_center()
        if self is GeostoreEstablishmentProtoType.TYPE_HEALTH_RESOURCES:
            return type_health_resources()
        if self is GeostoreEstablishmentProtoType.TYPE_NUTRITION:
            return type_nutrition()
        if self is GeostoreEstablishmentProtoType.TYPE_VISION:
            return type_vision()
        if self is GeostoreEstablishmentProtoType.TYPE_COUNSELING:
            return type_counseling()
        if self is GeostoreEstablishmentProtoType.TYPE_MASSAGE:
            return type_massage()
        if self is GeostoreEstablishmentProtoType.TYPE_BLOOD_BANK:
            return type_blood_bank()
        if self is GeostoreEstablishmentProtoType.TYPE_HEARING:
            return type_hearing()
        if self is GeostoreEstablishmentProtoType.TYPE_HOME_GARDEN:
            return type_home_garden()
        if self is GeostoreEstablishmentProtoType.TYPE_INTERIOR_DECOR:
            return type_interior_decor()
        if self is GeostoreEstablishmentProtoType.TYPE_DOMESTIC_SERVICES:
            return type_domestic_services()
        if self is GeostoreEstablishmentProtoType.TYPE_APPLIANCES:
            return type_appliances()
        if self is GeostoreEstablishmentProtoType.TYPE_PEST_CONTROL:
            return type_pest_control()
        if self is GeostoreEstablishmentProtoType.TYPE_GARDENING:
            return type_gardening()
        if self is GeostoreEstablishmentProtoType.TYPE_ELECTRONICS:
            return type_electronics()
        if self is GeostoreEstablishmentProtoType.TYPE_COMPUTER:
            return type_computer()
        if self is GeostoreEstablishmentProtoType.TYPE_COMPUTER_HARDWARE:
            return type_computer_hardware()
        if self is GeostoreEstablishmentProtoType.TYPE_COMPUTER_SECURITY:
            return type_computer_security()
        if self is GeostoreEstablishmentProtoType.TYPE_COMPUTER_SOFTWARE:
            return type_computer_software()
        if self is GeostoreEstablishmentProtoType.TYPE_COMPUTER_SUPPORT:
            return type_computer_support()
        if self is GeostoreEstablishmentProtoType.TYPE_AUDIO_DEVICES:
            return type_audio_devices()
        if self is GeostoreEstablishmentProtoType.TYPE_VIDEO_DEVICES:
            return type_video_devices()
        if self is GeostoreEstablishmentProtoType.TYPE_REAL_ESTATE:
            return type_real_estate()
        if self is GeostoreEstablishmentProtoType.TYPE_OFFICE_SERVICES:
            return type_office_services()
        if self is GeostoreEstablishmentProtoType.TYPE_ENTERTAINMENT:
            return type_entertainment()
        if self is GeostoreEstablishmentProtoType.TYPE_GAMES:
            return type_games()
        if self is GeostoreEstablishmentProtoType.TYPE_CASINO:
            return type_casino()
        if self is GeostoreEstablishmentProtoType.TYPE_LOTTO:
            return type_lotto()
        if self is GeostoreEstablishmentProtoType.TYPE_VIDEO:
            return type_video()
        if self is GeostoreEstablishmentProtoType.TYPE_CLUBS:
            return type_clubs()
        if self is GeostoreEstablishmentProtoType.TYPE_DISCOTHEQUE:
            return type_discotheque()
        if self is GeostoreEstablishmentProtoType.TYPE_ANIMATION:
            return type_animation()
        if self is GeostoreEstablishmentProtoType.TYPE_MODELING:
            return type_modeling()
        if self is GeostoreEstablishmentProtoType.TYPE_HUMOR:
            return type_humor()
        if self is GeostoreEstablishmentProtoType.TYPE_MOVIES:
            return type_movies()
        if self is GeostoreEstablishmentProtoType.TYPE_MOVIE_RENTAL:
            return type_movie_rental()
        if self is GeostoreEstablishmentProtoType.TYPE_MOVIE_THEATER:
            return type_movie_theater()
        if self is GeostoreEstablishmentProtoType.TYPE_MUSIC:
            return type_music()
        if self is GeostoreEstablishmentProtoType.TYPE_RADIO:
            return type_radio()
        if self is GeostoreEstablishmentProtoType.TYPE_TV:
            return type_tv()
        if self is GeostoreEstablishmentProtoType.TYPE_BAR:
            return type_bar()
        if self is GeostoreEstablishmentProtoType.TYPE_PRINT_MEDIA:
            return type_print_media()
        if self is GeostoreEstablishmentProtoType.TYPE_ADULT:
            return type_adult()
        if self is GeostoreEstablishmentProtoType.TYPE_SEXUAL_SERVICES:
            return type_sexual_services()
        if self is GeostoreEstablishmentProtoType.TYPE_ANIMALS:
            return type_animals()
        if self is GeostoreEstablishmentProtoType.TYPE_PETS:
            return type_pets()
        if self is GeostoreEstablishmentProtoType.TYPE_FISHERY:
            return type_fishery()
        if self is GeostoreEstablishmentProtoType.TYPE_ARTS:
            return type_arts()
        if self is GeostoreEstablishmentProtoType.TYPE_BOOKS:
            return type_books()
        if self is GeostoreEstablishmentProtoType.TYPE_PERFORMING_ARTS:
            return type_performing_arts()
        if self is GeostoreEstablishmentProtoType.TYPE_GALLERY:
            return type_gallery()
        if self is GeostoreEstablishmentProtoType.TYPE_AUTOMOTIVE:
            return type_automotive()
        if self is GeostoreEstablishmentProtoType.TYPE_PARTS:
            return type_parts()
        if self is GeostoreEstablishmentProtoType.TYPE_AUTO_FINANCE:
            return type_auto_finance()
        if self is GeostoreEstablishmentProtoType.TYPE_AUTO_INSURANCE:
            return type_auto_insurance()
        if self is GeostoreEstablishmentProtoType.TYPE_RV:
            return type_rv()
        if self is GeostoreEstablishmentProtoType.TYPE_MOTORCYCLES:
            return type_motorcycles()
        if self is GeostoreEstablishmentProtoType.TYPE_CARS:
            return type_cars()
        if self is GeostoreEstablishmentProtoType.TYPE_TRUCKS_SUVS:
            return type_trucks_suvs()
        if self is GeostoreEstablishmentProtoType.TYPE_LICENSING:
            return type_licensing()
        if self is GeostoreEstablishmentProtoType.TYPE_MAINTENANCE:
            return type_maintenance()
        if self is GeostoreEstablishmentProtoType.TYPE_PERSONAL_CARE:
            return type_personal_care()
        if self is GeostoreEstablishmentProtoType.TYPE_BODY_ART:
            return type_body_art()
        if self is GeostoreEstablishmentProtoType.TYPE_COSMETICS:
            return type_cosmetics()
        if self is GeostoreEstablishmentProtoType.TYPE_FITNESS:
            return type_fitness()
        if self is GeostoreEstablishmentProtoType.TYPE_YOGA_CENTER:
            return type_yoga_center()
        if self is GeostoreEstablishmentProtoType.TYPE_GYM:
            return type_gym()
        if self is GeostoreEstablishmentProtoType.TYPE_HAIR_CARE:
            return type_hair_care()
        if self is GeostoreEstablishmentProtoType.TYPE_SPA:
            return type_spa()
        if self is GeostoreEstablishmentProtoType.TYPE_BEAUTY_SALON:
            return type_beauty_salon()
        if self is GeostoreEstablishmentProtoType.TYPE_CORPORATE_EVENTS:
            return type_corporate_events()
        if self is GeostoreEstablishmentProtoType.TYPE_HUMAN_RESOURCES:
            return type_human_resources()
        if self is GeostoreEstablishmentProtoType.TYPE_FOOD_AND_DRINK:
            return type_food_and_drink()
        if self is GeostoreEstablishmentProtoType.TYPE_BEVERAGE:
            return type_beverage()
        if self is GeostoreEstablishmentProtoType.TYPE_RECIPES:
            return type_recipes()
        if self is GeostoreEstablishmentProtoType.TYPE_COOKWARE:
            return type_cookware()
        if self is GeostoreEstablishmentProtoType.TYPE_CULINARY:
            return type_culinary()
        if self is GeostoreEstablishmentProtoType.TYPE_RETAIL:
            return type_retail()
        if self is GeostoreEstablishmentProtoType.TYPE_RESTAURANT:
            return type_restaurant()
        if self is GeostoreEstablishmentProtoType.TYPE_COFFEE:
            return type_coffee()
        if self is GeostoreEstablishmentProtoType.TYPE_BAKERY:
            return type_bakery()
        if self is GeostoreEstablishmentProtoType.TYPE_FOOD_CENTER:
            return type_food_center()
        if self is GeostoreEstablishmentProtoType.TYPE_TEA:
            return type_tea()
        if self is GeostoreEstablishmentProtoType.TYPE_CAFE:
            return type_cafe()
        if self is GeostoreEstablishmentProtoType.TYPE_WINERY:
            return type_winery()
        if self is GeostoreEstablishmentProtoType.TYPE_BREWERY:
            return type_brewery()
        if self is GeostoreEstablishmentProtoType.TYPE_FAST_FOOD:
            return type_fast_food()
        if self is GeostoreEstablishmentProtoType.TYPE_FOOD_DELIVERY:
            return type_food_delivery()
        if self is GeostoreEstablishmentProtoType.TYPE_INTERNET:
            return type_internet()
        if self is GeostoreEstablishmentProtoType.TYPE_WEB_DESIGN:
            return type_web_design()
        if self is GeostoreEstablishmentProtoType.TYPE_WEB_HOSTING:
            return type_web_hosting()
        if self is GeostoreEstablishmentProtoType.TYPE_WEB_SERVICES:
            return type_web_services()
        if self is GeostoreEstablishmentProtoType.TYPE_LIFESTYLE:
            return type_lifestyle()
        if self is GeostoreEstablishmentProtoType.TYPE_PHOTO_VIDEO:
            return type_photo_video()
        if self is GeostoreEstablishmentProtoType.TYPE_ACTIVITIES:
            return type_activities()
        if self is GeostoreEstablishmentProtoType.TYPE_BOATING:
            return type_boating()
        if self is GeostoreEstablishmentProtoType.TYPE_CYCLING:
            return type_cycling()
        if self is GeostoreEstablishmentProtoType.TYPE_EQUESTRIAN:
            return type_equestrian()
        if self is GeostoreEstablishmentProtoType.TYPE_FISHING:
            return type_fishing()
        if self is GeostoreEstablishmentProtoType.TYPE_HIKING:
            return type_hiking()
        if self is GeostoreEstablishmentProtoType.TYPE_HUNTING:
            return type_hunting()
        if self is GeostoreEstablishmentProtoType.TYPE_SWIMMING:
            return type_swimming()
        if self is GeostoreEstablishmentProtoType.TYPE_GOLF:
            return type_golf()
        if self is GeostoreEstablishmentProtoType.TYPE_GOLF_COURSE:
            return type_golf_course()
        if self is GeostoreEstablishmentProtoType.TYPE_BASEBALL:
            return type_baseball()
        if self is GeostoreEstablishmentProtoType.TYPE_BASKETBALL:
            return type_basketball()
        if self is GeostoreEstablishmentProtoType.TYPE_HOCKEY:
            return type_hockey()
        if self is GeostoreEstablishmentProtoType.TYPE_MOTOR_SPORTS:
            return type_motor_sports()
        if self is GeostoreEstablishmentProtoType.TYPE_WINTER_SPORTS:
            return type_winter_sports()
        if self is GeostoreEstablishmentProtoType.TYPE_FOOTBALL:
            return type_football()
        if self is GeostoreEstablishmentProtoType.TYPE_SOCCER:
            return type_soccer()
        if self is GeostoreEstablishmentProtoType.TYPE_ICE_SKATING:
            return type_ice_skating()
        if self is GeostoreEstablishmentProtoType.TYPE_BOXING:
            return type_boxing()
        if self is GeostoreEstablishmentProtoType.TYPE_CRICKET:
            return type_cricket()
        if self is GeostoreEstablishmentProtoType.TYPE_ROWING:
            return type_rowing()
        if self is GeostoreEstablishmentProtoType.TYPE_RUGBY:
            return type_rugby()
        if self is GeostoreEstablishmentProtoType.TYPE_RACQUET_SPORTS:
            return type_racquet_sports()
        if self is GeostoreEstablishmentProtoType.TYPE_ROCK_CLIMBING:
            return type_rock_climbing()
        if self is GeostoreEstablishmentProtoType.TYPE_REFERENCES:
            return type_references()
        if self is GeostoreEstablishmentProtoType.TYPE_MAPS:
            return type_maps()
        if self is GeostoreEstablishmentProtoType.TYPE_TIME:
            return type_time()
        if self is GeostoreEstablishmentProtoType.TYPE_SCIENTIFIC_EQUIPMENT:
            return type_scientific_equipment()
        if self is GeostoreEstablishmentProtoType.TYPE_TELECOMMUNICATIONS:
            return type_telecommunications()
        if self is GeostoreEstablishmentProtoType.TYPE_EVENT_VENUE:
            return type_event_venue()
        if self is GeostoreEstablishmentProtoType.TYPE_BANQUET_HALL:
            return type_banquet_hall()
        if self is GeostoreEstablishmentProtoType.TYPE_CONFERENCE_HALL:
            return type_conference_hall()
        if self is GeostoreEstablishmentProtoType.TYPE_WEDDING_HALL:
            return type_wedding_hall()
        if self is GeostoreEstablishmentProtoType.TYPE_EXHIBITION_HALL:
            return type_exhibition_hall()
        if self is GeostoreEstablishmentProtoType.TYPE_COMMUNITY_CENTER:
            return type_community_center()
        if self is GeostoreEstablishmentProtoType.TYPE_AUDITORIUM:
            return type_auditorium()
        if self is GeostoreEstablishmentProtoType.TYPE_FUNCTION_HALL:
            return type_function_hall()
        if self is GeostoreEstablishmentProtoType.TYPE_CONCERT_HALL:
            return type_concert_hall()
        if self is GeostoreEstablishmentProtoType.TYPE_AMPHITHEATER:
            return type_amphitheater()
        if self is GeostoreEstablishmentProtoType.TYPE_LAUNDRY:
            return type_laundry()
        if self is GeostoreEstablishmentProtoType.TYPE_LAUNDROMAT:
            return type_laundromat()
        if self is GeostoreEstablishmentProtoType.TYPE_DRY_CLEANER:
            return type_dry_cleaner()
        if self is GeostoreEstablishmentProtoType.TYPE_MORTUARY:
            return type_mortuary()
        if self is GeostoreEstablishmentProtoType.TYPE_REPAIR_AND_MAINTENANCE:
            return type_repair_and_maintenance()
        if self is GeostoreEstablishmentProtoType.TYPE_GOVERNMENT:
            return type_government()
        if self is GeostoreEstablishmentProtoType.TYPE_BORDER_CROSSING:
            return type_border_crossing()
        if self is GeostoreEstablishmentProtoType.TYPE_CITY_HALL:
            return type_city_hall()
        if self is GeostoreEstablishmentProtoType.TYPE_COURTHOUSE:
            return type_courthouse()
        if self is GeostoreEstablishmentProtoType.TYPE_EMBASSY:
            return type_embassy()
        if self is GeostoreEstablishmentProtoType.TYPE_LIBRARY:
            return type_library()
        if self is GeostoreEstablishmentProtoType.TYPE_PRISON:
            return type_prison()
        if self is GeostoreEstablishmentProtoType.TYPE_TAX_OFFICE:
            return type_tax_office()
        if self is GeostoreEstablishmentProtoType.TYPE_PROSECUTORS_OFFICE:
            return type_prosecutors_office()
        if self is GeostoreEstablishmentProtoType.TYPE_CONGRESS:
            return type_congress()
        if self is GeostoreEstablishmentProtoType.TYPE_TOWN_COUNCIL:
            return type_town_council()
        if self is GeostoreEstablishmentProtoType.TYPE_CAPITOL_BUILDING:
            return type_capitol_building()
        if self is GeostoreEstablishmentProtoType.TYPE_VOTING_FACILITY:
            return type_voting_facility()
        if self is GeostoreEstablishmentProtoType.TYPE_CHECKPOINT:
            return type_checkpoint()
        if self is GeostoreEstablishmentProtoType.TYPE_SCHOOL:
            return type_school()
        if self is GeostoreEstablishmentProtoType.TYPE_UNIVERSITY:
            return type_university()
        if self is GeostoreEstablishmentProtoType.TYPE_ORPHANAGE:
            return type_orphanage()
        if self is GeostoreEstablishmentProtoType.TYPE_KINDERGARTEN:
            return type_kindergarten()
        if self is GeostoreEstablishmentProtoType.TYPE_DAYCARE:
            return type_daycare()
        if self is GeostoreEstablishmentProtoType.TYPE_ACADEMY:
            return type_academy()
        if self is GeostoreEstablishmentProtoType.TYPE_TRADE_SCHOOL:
            return type_trade_school()
        if self is GeostoreEstablishmentProtoType.TYPE_SKILL_INSTRUCTION:
            return type_skill_instruction()
        if self is GeostoreEstablishmentProtoType.TYPE_EMERGENCY:
            return type_emergency()
        if self is GeostoreEstablishmentProtoType.TYPE_HOSPITAL:
            return type_hospital()
        if self is GeostoreEstablishmentProtoType.TYPE_PHARMACY:
            return type_pharmacy()
        if self is GeostoreEstablishmentProtoType.TYPE_POLICE:
            return type_police()
        if self is GeostoreEstablishmentProtoType.TYPE_FIRE:
            return type_fire()
        if self is GeostoreEstablishmentProtoType.TYPE_DOCTOR:
            return type_doctor()
        if self is GeostoreEstablishmentProtoType.TYPE_DENTIST:
            return type_dentist()
        if self is GeostoreEstablishmentProtoType.TYPE_VETERINARIAN:
            return type_veterinarian()
        if self is GeostoreEstablishmentProtoType.TYPE_FIRST_AID:
            return type_first_aid()
        if self is GeostoreEstablishmentProtoType.TYPE_CIVIL_DEFENSE:
            return type_civil_defense()
        if self is GeostoreEstablishmentProtoType.TYPE_TOURIST_DESTINATION:
            return type_tourist_destination()
        if self is GeostoreEstablishmentProtoType.TYPE_ECO_TOURIST_DESTINATION:
            return type_eco_tourist_destination()
        if self is GeostoreEstablishmentProtoType.TYPE_BIRD_WATCHING:
            return type_bird_watching()
        if self is GeostoreEstablishmentProtoType.TYPE_NATURE_RESERVE:
            return type_nature_reserve()
        if self is GeostoreEstablishmentProtoType.TYPE_MUSEUM:
            return type_museum()
        if self is GeostoreEstablishmentProtoType.TYPE_VISITOR_CENTER:
            return type_visitor_center()
        if self is GeostoreEstablishmentProtoType.TYPE_OBSERVATION_DECK:
            return type_observation_deck()
        if self is GeostoreEstablishmentProtoType.TYPE_OBSERVATORY:
            return type_observatory()
        if self is GeostoreEstablishmentProtoType.TYPE_SCENIC_POINT:
            return type_scenic_point()
        if self is GeostoreEstablishmentProtoType.TYPE_ZOO:
            return type_zoo()
        if self is GeostoreEstablishmentProtoType.TYPE_AQUARIUM:
            return type_aquarium()
        if self is GeostoreEstablishmentProtoType.TYPE_AMUSEMENT_PARK:
            return type_amusement_park()
        if self is GeostoreEstablishmentProtoType.TYPE_MONUMENT:
            return type_monument()
        if self is GeostoreEstablishmentProtoType.TYPE_PALACE:
            return type_palace()
        if self is GeostoreEstablishmentProtoType.TYPE_FORT:
            return type_fort()
        if self is GeostoreEstablishmentProtoType.TYPE_TOWER:
            return type_tower()
        if self is GeostoreEstablishmentProtoType.TYPE_LIGHTHOUSE:
            return type_lighthouse()
        if self is GeostoreEstablishmentProtoType.TYPE_TEMPLE:
            return type_temple()
        if self is GeostoreEstablishmentProtoType.TYPE_CHURCH:
            return type_church()
        if self is GeostoreEstablishmentProtoType.TYPE_GURUDWARA:
            return type_gurudwara()
        if self is GeostoreEstablishmentProtoType.TYPE_HINDU_TEMPLE:
            return type_hindu_temple()
        if self is GeostoreEstablishmentProtoType.TYPE_MOSQUE:
            return type_mosque()
        if self is GeostoreEstablishmentProtoType.TYPE_SYNAGOGUE:
            return type_synagogue()
        if self is GeostoreEstablishmentProtoType.TYPE_BUDDHIST_TEMPLE:
            return type_buddhist_temple()
        if self is GeostoreEstablishmentProtoType.TYPE_JAIN_TEMPLE:
            return type_jain_temple()
        if self is GeostoreEstablishmentProtoType.TYPE_BAHAI_TEMPLE:
            return type_bahai_temple()
        if self is GeostoreEstablishmentProtoType.TYPE_SHINTO_TEMPLE:
            return type_shinto_temple()
        if self is GeostoreEstablishmentProtoType.TYPE_MORMON_TEMPLE:
            return type_mormon_temple()
        if self is GeostoreEstablishmentProtoType.TYPE_SPORTS_COMPLEX:
            return type_sports_complex()
        if self is GeostoreEstablishmentProtoType.TYPE_STADIUM:
            return type_stadium()
        if self is GeostoreEstablishmentProtoType.TYPE_BOWLING:
            return type_bowling()
        if self is GeostoreEstablishmentProtoType.TYPE_BADMINTON:
            return type_badminton()
        if self is GeostoreEstablishmentProtoType.TYPE_TENNIS:
            return type_tennis()
        if self is GeostoreEstablishmentProtoType.TYPE_TABLE_TENNIS:
            return type_table_tennis()
        if self is GeostoreEstablishmentProtoType.TYPE_PARK:
            return type_park()
        if self is GeostoreEstablishmentProtoType.TYPE_LOCAL_PARK:
            return type_local_park()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_PARK:
            return type_national_park()
        if self is GeostoreEstablishmentProtoType.TYPE_US_NATIONAL_PARK:
            return type_us_national_park()
        if self is GeostoreEstablishmentProtoType.TYPE_US_NATIONAL_MONUMENT:
            return type_us_national_monument()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_FOREST:
            return type_national_forest()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_GRASSLAND:
            return type_national_grassland()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_PRESERVE:
            return type_national_preserve()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_RECREATION_AREA:
            return type_national_recreation_area()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_MONUMENT:
            return type_national_monument()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_HISTORIC_AREA:
            return type_national_historic_area()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_SCENIC_AREA:
            return type_national_scenic_area()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_SCENIC_ROADWAY_AREA:
            return type_national_scenic_roadway_area()
        if self is GeostoreEstablishmentProtoType.TYPE_NATIONAL_SCENIC_RIVER_AREA:
            return type_national_scenic_river_area()
        if self is GeostoreEstablishmentProtoType.TYPE_PROVINCIAL_PARK:
            return type_provincial_park()
        if self is GeostoreEstablishmentProtoType.TYPE_PROVINCIAL_FOREST:
            return type_provincial_forest()
        if self is GeostoreEstablishmentProtoType.TYPE_CAMPGROUNDS:
            return type_campgrounds()
        if self is GeostoreEstablishmentProtoType.TYPE_WILDERNESS_AREA:
            return type_wilderness_area()
        if self is GeostoreEstablishmentProtoType.TYPE_WILDLIFE_AREA:
            return type_wildlife_area()
        if self is GeostoreEstablishmentProtoType.TYPE_BOTANICAL_GARDEN:
            return type_botanical_garden()
        if self is GeostoreEstablishmentProtoType.TYPE_GARDEN:
            return type_garden()
        if self is GeostoreEstablishmentProtoType.TYPE_ARBORETUM:
            return type_arboretum()
        if self is GeostoreEstablishmentProtoType.TYPE_MARINE_PROTECTED_AREA:
            return type_marine_protected_area()
        if self is GeostoreEstablishmentProtoType.TYPE_AIRPORT:
            return type_airport()
        if self is GeostoreEstablishmentProtoType.TYPE_TARMAC:
            return type_tarmac()
        if self is GeostoreEstablishmentProtoType.TYPE_HELIPORT:
            return type_heliport()
        if self is GeostoreEstablishmentProtoType.TYPE_SEAPLANE_BASE:
            return type_seaplane_base()
        if self is GeostoreEstablishmentProtoType.TYPE_MILITARY_AIRBASE:
            return type_military_airbase()
        if self is GeostoreEstablishmentProtoType.TYPE_CEMETERY:
            return type_cemetery()
        if self is GeostoreEstablishmentProtoType.TYPE_MILITARY:
            return type_military()
        if self is GeostoreEstablishmentProtoType.TYPE_ENCLOSED_TRAFFIC_AREA:
            return type_enclosed_traffic_area()
        if self is GeostoreEstablishmentProtoType.TYPE_PARKING:
            return type_parking()
        if self is GeostoreEstablishmentProtoType.TYPE_OFF_ROAD_AREA:
            return type_off_road_area()
        if self is GeostoreEstablishmentProtoType.TYPE_POST_OFFICE:
            return type_post_office()
        if self is GeostoreEstablishmentProtoType.TYPE_HOUSING_DEVELOPMENT:
            return type_housing_development()
        if self is GeostoreEstablishmentProtoType.TYPE_BRIDGE:
            return type_bridge()
        if self is GeostoreEstablishmentProtoType.TYPE_ARCHAEOLOGICAL:
            return type_archaeological()
        if self is GeostoreEstablishmentProtoType.TYPE_HISTORICAL:
            return type_historical()
        if self is GeostoreEstablishmentProtoType.TYPE_RUINS:
            return type_ruins()
        if self is GeostoreEstablishmentProtoType.TYPE_TUNNEL:
            return type_tunnel()
        if self is GeostoreEstablishmentProtoType.TYPE_RESIDENTIAL_DWELLING:
            return type_residential_dwelling()
        if self is GeostoreEstablishmentProtoType.TYPE_DETACHED_DWELLING:
            return type_detached_dwelling()
        if self is GeostoreEstablishmentProtoType.TYPE_ATTACHED_DWELLING:
            return type_attached_dwelling()
        if self is GeostoreEstablishmentProtoType.TYPE_APARTMENT:
            return type_apartment()
        if self is GeostoreEstablishmentProtoType.TYPE_GATED_COMMUNITY:
            return type_gated_community()
        if self is GeostoreEstablishmentProtoType.TYPE_RETIREMENT_HOME:
            return type_retirement_home()
        if self is GeostoreEstablishmentProtoType.TYPE_TOLL_BOOTH:
            return type_toll_booth()
        if self is GeostoreEstablishmentProtoType.TYPE_CULTURAL:
            return type_cultural()
        if self is GeostoreEstablishmentProtoType.TYPE_CULTURAL_CENTER:
            return type_cultural_center()
        if self is GeostoreEstablishmentProtoType.TYPE_OVERPASS:
            return type_overpass()
        if self is GeostoreEstablishmentProtoType.TYPE_REST_ROOM:
            return type_rest_room()
        if self is GeostoreEstablishmentProtoType.TYPE_PUBLIC_PHONE:
            return type_public_phone()
        if self is GeostoreEstablishmentProtoType.TYPE_PHONE_BOOTH:
            return type_phone_booth()
        if self is GeostoreEstablishmentProtoType.TYPE_MANNED_PCO:
            return type_manned_pco()
        if self is GeostoreEstablishmentProtoType.TYPE_RESEARCH_INSTITUTE:
            return type_research_institute()
        if self is GeostoreEstablishmentProtoType.TYPE_NON_GOVERNMENTAL_ORGANIZATION:
            return type_non_governmental_organization()
        if self is GeostoreEstablishmentProtoType.TYPE_OFFICE_PARK:
            return type_office_park()
        if self is GeostoreEstablishmentProtoType.TYPE_MEDITATION_CENTER:
            return type_meditation_center()
        if self is GeostoreEstablishmentProtoType.TYPE_RELIGIOUS:
            return type_religious()
        if self is GeostoreEstablishmentProtoType.TYPE_MONASTERY:
            return type_monastery()
        if self is GeostoreEstablishmentProtoType.TYPE_ASHRAM:
            return type_ashram()
        if self is GeostoreEstablishmentProtoType.TYPE_PAGODA:
            return type_pagoda()
        if self is GeostoreEstablishmentProtoType.TYPE_MISSION:
            return type_mission()
        if self is GeostoreEstablishmentProtoType.TYPE_PILGRIM_DESTINATION:
            return type_pilgrim_destination()
        if self is GeostoreEstablishmentProtoType.TYPE_SOCIAL_SERVICE:
            return type_social_service()
        if self is GeostoreEstablishmentProtoType.TYPE_RANGER_STATION:
            return type_ranger_station()
        if self is GeostoreEstablishmentProtoType.TYPE_TRANSIT_STATION:
            return type_transit_station()
        if self is GeostoreEstablishmentProtoType.TYPE_BUS_STATION:
            return type_bus_station()
        if self is GeostoreEstablishmentProtoType.TYPE_TRAMWAY_STATION:
            return type_tramway_station()
        if self is GeostoreEstablishmentProtoType.TYPE_TRAIN_STATION:
            return type_train_station()
        if self is GeostoreEstablishmentProtoType.TYPE_SUBWAY_STATION:
            return type_subway_station()
        if self is GeostoreEstablishmentProtoType.TYPE_FERRY_TERMINAL:
            return type_ferry_terminal()
        if self is GeostoreEstablishmentProtoType.TYPE_CABLE_CAR_STATION:
            return type_cable_car_station()
        if self is GeostoreEstablishmentProtoType.TYPE_GONDOLA_LIFT_STATION:
            return type_gondola_lift_station()
        if self is GeostoreEstablishmentProtoType.TYPE_FUNICULAR_STATION:
            return type_funicular_station()
        if self is GeostoreEstablishmentProtoType.TYPE_HORSE_CARRIAGE_STATION:
            return type_horse_carriage_station()
        if self is GeostoreEstablishmentProtoType.TYPE_MONORAIL_STATION:
            return type_monorail_station()
        if self is GeostoreEstablishmentProtoType.TYPE_SEAPORT:
            return type_seaport()
        if self is GeostoreEstablishmentProtoType.TYPE_NATURAL_FEATURE:
            return type_natural_feature()
        if self is GeostoreEstablishmentProtoType.TYPE_ELEVATED:
            return type_elevated()
        if self is GeostoreEstablishmentProtoType.TYPE_PEAK:
            return type_peak()
