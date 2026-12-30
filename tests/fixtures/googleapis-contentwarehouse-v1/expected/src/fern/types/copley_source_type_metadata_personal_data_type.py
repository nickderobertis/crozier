

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CopleySourceTypeMetadataPersonalDataType(enum.StrEnum):
    PERSONAL_UNKNOWN = "PERSONAL_UNKNOWN"
    PERSONAL_HOTEL = "PERSONAL_HOTEL"
    PERSONAL_RESTAURANT = "PERSONAL_RESTAURANT"
    PERSONAL_PARKING = "PERSONAL_PARKING"
    PERSONAL_FLIGHT = "PERSONAL_FLIGHT"
    PERSONAL_SOCIAL_EVENT = "PERSONAL_SOCIAL_EVENT"
    PERSONAL_MAPS_ALIAS = "PERSONAL_MAPS_ALIAS"
    PERSONAL_CONTACT = "PERSONAL_CONTACT"
    PERSONAL_PROFILE = "PERSONAL_PROFILE"
    PERSONAL_BILL = "PERSONAL_BILL"
    PERSONAL_CAR_RENTAL = "PERSONAL_CAR_RENTAL"
    PERSONAL_GENERIC_EVENT = "PERSONAL_GENERIC_EVENT"
    PERSONAL_TRAIN = "PERSONAL_TRAIN"
    PERSONAL_BUS = "PERSONAL_BUS"
    PERSONAL_TAXI = "PERSONAL_TAXI"
    PERSONAL_FERRY = "PERSONAL_FERRY"
    PERSONAL_PHONE_NUMBER = "PERSONAL_PHONE_NUMBER"
    PERSONAL_DEVICE = "PERSONAL_DEVICE"
    PERSONAL_PREFERENCE = "PERSONAL_PREFERENCE"
    PERSONAL_DIETARY_RESTRICTION = "PERSONAL_DIETARY_RESTRICTION"
    PERSONAL_MEDIA_HABITUAL_CACHE = "PERSONAL_MEDIA_HABITUAL_CACHE"
    PERSONAL_NEWS_PREFERENCE = "PERSONAL_NEWS_PREFERENCE"
    PERSONAL_FAVORITE = "PERSONAL_FAVORITE"
    PERSONAL_GAMER_CONTACT = "PERSONAL_GAMER_CONTACT"

    def visit(
        self,
        personal_unknown: typing.Callable[[], T_Result],
        personal_hotel: typing.Callable[[], T_Result],
        personal_restaurant: typing.Callable[[], T_Result],
        personal_parking: typing.Callable[[], T_Result],
        personal_flight: typing.Callable[[], T_Result],
        personal_social_event: typing.Callable[[], T_Result],
        personal_maps_alias: typing.Callable[[], T_Result],
        personal_contact: typing.Callable[[], T_Result],
        personal_profile: typing.Callable[[], T_Result],
        personal_bill: typing.Callable[[], T_Result],
        personal_car_rental: typing.Callable[[], T_Result],
        personal_generic_event: typing.Callable[[], T_Result],
        personal_train: typing.Callable[[], T_Result],
        personal_bus: typing.Callable[[], T_Result],
        personal_taxi: typing.Callable[[], T_Result],
        personal_ferry: typing.Callable[[], T_Result],
        personal_phone_number: typing.Callable[[], T_Result],
        personal_device: typing.Callable[[], T_Result],
        personal_preference: typing.Callable[[], T_Result],
        personal_dietary_restriction: typing.Callable[[], T_Result],
        personal_media_habitual_cache: typing.Callable[[], T_Result],
        personal_news_preference: typing.Callable[[], T_Result],
        personal_favorite: typing.Callable[[], T_Result],
        personal_gamer_contact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_UNKNOWN:
            return personal_unknown()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_HOTEL:
            return personal_hotel()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_RESTAURANT:
            return personal_restaurant()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_PARKING:
            return personal_parking()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_FLIGHT:
            return personal_flight()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_SOCIAL_EVENT:
            return personal_social_event()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_MAPS_ALIAS:
            return personal_maps_alias()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_CONTACT:
            return personal_contact()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_PROFILE:
            return personal_profile()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_BILL:
            return personal_bill()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_CAR_RENTAL:
            return personal_car_rental()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_GENERIC_EVENT:
            return personal_generic_event()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_TRAIN:
            return personal_train()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_BUS:
            return personal_bus()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_TAXI:
            return personal_taxi()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_FERRY:
            return personal_ferry()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_PHONE_NUMBER:
            return personal_phone_number()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_DEVICE:
            return personal_device()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_PREFERENCE:
            return personal_preference()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_DIETARY_RESTRICTION:
            return personal_dietary_restriction()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_MEDIA_HABITUAL_CACHE:
            return personal_media_habitual_cache()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_NEWS_PREFERENCE:
            return personal_news_preference()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_FAVORITE:
            return personal_favorite()
        if self is CopleySourceTypeMetadataPersonalDataType.PERSONAL_GAMER_CONTACT:
            return personal_gamer_contact()
