

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalAmenitiesTypeItem(enum.StrEnum):
    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    AIR_CONDITIONED = "AIR_CONDITIONED"
    BAR = "BAR"
    BEACH = "BEACH"
    BREAKFAST = "BREAKFAST"
    FREE_BREAKFAST = "FREE_BREAKFAST"
    FREE_PARKING = "FREE_PARKING"
    FREE_WIFI = "FREE_WIFI"
    GYM = "GYM"
    HEATED_POOL = "HEATED_POOL"
    HOT_TUB = "HOT_TUB"
    IN_ROOM_HOT_TUB = "IN_ROOM_HOT_TUB"
    INDOOR_POOL = "INDOOR_POOL"
    KID_FRIENDLY = "KID_FRIENDLY"
    NON_SMOKING = "NON_SMOKING"
    PET_FRIENDLY = "PET_FRIENDLY"
    POOL = "POOL"
    RESTAURANT = "RESTAURANT"
    SMOKING = "SMOKING"
    TRUCK_PARKING = "TRUCK_PARKING"
    WIFI = "WIFI"
    DEAL = "DEAL"
    LAST_MINUTE = "LAST_MINUTE"
    ALL_INCLUSIVE = "ALL_INCLUSIVE"
    PARKING = "PARKING"
    SPA = "SPA"
    FREE_PET_FRIENDLY = "FREE_PET_FRIENDLY"
    WIFI_IN_ROOM = "WIFI_IN_ROOM"
    ALL_INCLUSIVE_ONLY = "ALL_INCLUSIVE_ONLY"
    ROOM_SERVICE = "ROOM_SERVICE"
    OUTDOOR_POOL = "OUTDOOR_POOL"
    HAS24HOUR_FRONT_DESK = "HAS_24_HOUR_FRONT_DESK"
    FREE_GYM = "FREE_GYM"
    MASSAGE = "MASSAGE"
    SAUNA = "SAUNA"
    KIDS_ACTIVITIES = "KIDS_ACTIVITIES"
    KIDS_CLUB = "KIDS_CLUB"
    SUITE = "SUITE"
    BALCONY = "BALCONY"
    BATHTUB = "BATHTUB"
    HOUSEKEEPING = "HOUSEKEEPING"
    DAILY_HOUSEKEEPING = "DAILY_HOUSEKEEPING"
    DOG_FRIENDLY = "DOG_FRIENDLY"
    THERMAL_POOL = "THERMAL_POOL"
    TREADMILL = "TREADMILL"
    PRIVATE_BEACH = "PRIVATE_BEACH"
    VIEW_OF_CITY = "VIEW_OF_CITY"
    VIEW_OF_GARDEN = "VIEW_OF_GARDEN"
    VIEW_OF_LAKE = "VIEW_OF_LAKE"
    VIEW_OF_LANDMARK = "VIEW_OF_LANDMARK"
    VIEW_OF_OCEAN = "VIEW_OF_OCEAN"
    VIEW_OF_POOL = "VIEW_OF_POOL"
    VIEW_OF_VALLEY = "VIEW_OF_VALLEY"
    CASINO = "CASINO"
    KITCHEN = "KITCHEN"
    AVAILABLE_FOR_ESSENTIAL_WORKERS = "AVAILABLE_FOR_ESSENTIAL_WORKERS"
    FREE_CANCELLATION = "FREE_CANCELLATION"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        air_conditioned: typing.Callable[[], T_Result],
        bar: typing.Callable[[], T_Result],
        beach: typing.Callable[[], T_Result],
        breakfast: typing.Callable[[], T_Result],
        free_breakfast: typing.Callable[[], T_Result],
        free_parking: typing.Callable[[], T_Result],
        free_wifi: typing.Callable[[], T_Result],
        gym: typing.Callable[[], T_Result],
        heated_pool: typing.Callable[[], T_Result],
        hot_tub: typing.Callable[[], T_Result],
        in_room_hot_tub: typing.Callable[[], T_Result],
        indoor_pool: typing.Callable[[], T_Result],
        kid_friendly: typing.Callable[[], T_Result],
        non_smoking: typing.Callable[[], T_Result],
        pet_friendly: typing.Callable[[], T_Result],
        pool: typing.Callable[[], T_Result],
        restaurant: typing.Callable[[], T_Result],
        smoking: typing.Callable[[], T_Result],
        truck_parking: typing.Callable[[], T_Result],
        wifi: typing.Callable[[], T_Result],
        deal: typing.Callable[[], T_Result],
        last_minute: typing.Callable[[], T_Result],
        all_inclusive: typing.Callable[[], T_Result],
        parking: typing.Callable[[], T_Result],
        spa: typing.Callable[[], T_Result],
        free_pet_friendly: typing.Callable[[], T_Result],
        wifi_in_room: typing.Callable[[], T_Result],
        all_inclusive_only: typing.Callable[[], T_Result],
        room_service: typing.Callable[[], T_Result],
        outdoor_pool: typing.Callable[[], T_Result],
        has24hour_front_desk: typing.Callable[[], T_Result],
        free_gym: typing.Callable[[], T_Result],
        massage: typing.Callable[[], T_Result],
        sauna: typing.Callable[[], T_Result],
        kids_activities: typing.Callable[[], T_Result],
        kids_club: typing.Callable[[], T_Result],
        suite: typing.Callable[[], T_Result],
        balcony: typing.Callable[[], T_Result],
        bathtub: typing.Callable[[], T_Result],
        housekeeping: typing.Callable[[], T_Result],
        daily_housekeeping: typing.Callable[[], T_Result],
        dog_friendly: typing.Callable[[], T_Result],
        thermal_pool: typing.Callable[[], T_Result],
        treadmill: typing.Callable[[], T_Result],
        private_beach: typing.Callable[[], T_Result],
        view_of_city: typing.Callable[[], T_Result],
        view_of_garden: typing.Callable[[], T_Result],
        view_of_lake: typing.Callable[[], T_Result],
        view_of_landmark: typing.Callable[[], T_Result],
        view_of_ocean: typing.Callable[[], T_Result],
        view_of_pool: typing.Callable[[], T_Result],
        view_of_valley: typing.Callable[[], T_Result],
        casino: typing.Callable[[], T_Result],
        kitchen: typing.Callable[[], T_Result],
        available_for_essential_workers: typing.Callable[[], T_Result],
        free_cancellation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.UNKNOWN_TYPE:
            return unknown_type()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.AIR_CONDITIONED:
            return air_conditioned()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.BAR:
            return bar()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.BEACH:
            return beach()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.BREAKFAST:
            return breakfast()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.FREE_BREAKFAST:
            return free_breakfast()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.FREE_PARKING:
            return free_parking()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.FREE_WIFI:
            return free_wifi()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.GYM:
            return gym()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.HEATED_POOL:
            return heated_pool()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.HOT_TUB:
            return hot_tub()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.IN_ROOM_HOT_TUB:
            return in_room_hot_tub()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.INDOOR_POOL:
            return indoor_pool()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.KID_FRIENDLY:
            return kid_friendly()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.NON_SMOKING:
            return non_smoking()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.PET_FRIENDLY:
            return pet_friendly()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.POOL:
            return pool()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.RESTAURANT:
            return restaurant()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.SMOKING:
            return smoking()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.TRUCK_PARKING:
            return truck_parking()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.WIFI:
            return wifi()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.DEAL:
            return deal()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.LAST_MINUTE:
            return last_minute()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.ALL_INCLUSIVE:
            return all_inclusive()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.PARKING:
            return parking()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.SPA:
            return spa()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.FREE_PET_FRIENDLY:
            return free_pet_friendly()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.WIFI_IN_ROOM:
            return wifi_in_room()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.ALL_INCLUSIVE_ONLY:
            return all_inclusive_only()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.ROOM_SERVICE:
            return room_service()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.OUTDOOR_POOL:
            return outdoor_pool()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.HAS24HOUR_FRONT_DESK:
            return has24hour_front_desk()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.FREE_GYM:
            return free_gym()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.MASSAGE:
            return massage()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.SAUNA:
            return sauna()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.KIDS_ACTIVITIES:
            return kids_activities()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.KIDS_CLUB:
            return kids_club()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.SUITE:
            return suite()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.BALCONY:
            return balcony()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.BATHTUB:
            return bathtub()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.HOUSEKEEPING:
            return housekeeping()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.DAILY_HOUSEKEEPING:
            return daily_housekeeping()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.DOG_FRIENDLY:
            return dog_friendly()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.THERMAL_POOL:
            return thermal_pool()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.TREADMILL:
            return treadmill()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.PRIVATE_BEACH:
            return private_beach()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.VIEW_OF_CITY:
            return view_of_city()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.VIEW_OF_GARDEN:
            return view_of_garden()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.VIEW_OF_LAKE:
            return view_of_lake()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.VIEW_OF_LANDMARK:
            return view_of_landmark()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.VIEW_OF_OCEAN:
            return view_of_ocean()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.VIEW_OF_POOL:
            return view_of_pool()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.VIEW_OF_VALLEY:
            return view_of_valley()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.CASINO:
            return casino()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.KITCHEN:
            return kitchen()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.AVAILABLE_FOR_ESSENTIAL_WORKERS:
            return available_for_essential_workers()
        if self is NlpSemanticParsingLocalAmenitiesTypeItem.FREE_CANCELLATION:
            return free_cancellation()
