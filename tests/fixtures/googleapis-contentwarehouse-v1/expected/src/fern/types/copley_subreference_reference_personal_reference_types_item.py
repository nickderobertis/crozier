

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CopleySubreferenceReferencePersonalReferenceTypesItem(enum.StrEnum):
    PERSONAL_UNKNOWN_REFERENCE = "PERSONAL_UNKNOWN_REFERENCE"
    PERSONAL_HOTEL_REFERENCE = "PERSONAL_HOTEL_REFERENCE"
    PERSONAL_HOTEL_BOOKING_AGENT_REFERENCE = "PERSONAL_HOTEL_BOOKING_AGENT_REFERENCE"
    PERSONAL_RESTAURANT_REFERENCE = "PERSONAL_RESTAURANT_REFERENCE"
    PERSONAL_RESTAURANT_BOOKING_AGENT_REFERENCE = "PERSONAL_RESTAURANT_BOOKING_AGENT_REFERENCE"
    PERSONAL_PARKING_REFERENCE = "PERSONAL_PARKING_REFERENCE"
    PERSONAL_FLIGHT_REFERENCE = "PERSONAL_FLIGHT_REFERENCE"
    PERSONAL_GENERIC_SOCIAL_EVENT_REFERENCE = "PERSONAL_GENERIC_SOCIAL_EVENT_REFERENCE"
    PERSONAL_CONCERT_REFERENCE = "PERSONAL_CONCERT_REFERENCE"
    PERSONAL_SPORTS_REFERENCE = "PERSONAL_SPORTS_REFERENCE"
    PERSONAL_MOVIE_REFERENCE = "PERSONAL_MOVIE_REFERENCE"
    PERSONAL_TOUR_REFERENCE = "PERSONAL_TOUR_REFERENCE"
    PERSONAL_HOME_REFERENCE = "PERSONAL_HOME_REFERENCE"
    PERSONAL_WORK_REFERENCE = "PERSONAL_WORK_REFERENCE"
    PERSONAL_MAPS_ALIAS_REFERENCE = "PERSONAL_MAPS_ALIAS_REFERENCE"
    PERSONAL_CONTACT_REFERENCE = "PERSONAL_CONTACT_REFERENCE"
    PERSONAL_CONTACT_PERSON_REFERENCE = "PERSONAL_CONTACT_PERSON_REFERENCE"
    PERSONAL_CONTACT_LOCATION_REFERENCE = "PERSONAL_CONTACT_LOCATION_REFERENCE"
    PERSONAL_FAMILY_MEMBER_REFERENCE = "PERSONAL_FAMILY_MEMBER_REFERENCE"
    PERSONAL_CONTACT_BIRTHDAY_REFERENCE = "PERSONAL_CONTACT_BIRTHDAY_REFERENCE"
    PERSONAL_CONTACT_ADDRESS_REFERENCE = "PERSONAL_CONTACT_ADDRESS_REFERENCE"
    PERSONAL_RELATIONSHIP_REFERENCE = "PERSONAL_RELATIONSHIP_REFERENCE"
    PERSONAL_RELATIONSHIP_PERSON_REFERENCE = "PERSONAL_RELATIONSHIP_PERSON_REFERENCE"
    PERSONAL_RELATIONSHIP_LOCATION_REFERENCE = "PERSONAL_RELATIONSHIP_LOCATION_REFERENCE"
    PERSONAL_MEMORABLE_DATE_REFERENCE = "PERSONAL_MEMORABLE_DATE_REFERENCE"
    PERSONAL_MEMORY_ANNIVERSARY_DATE_REFERENCE = "PERSONAL_MEMORY_ANNIVERSARY_DATE_REFERENCE"
    PERSONAL_MEMORY_PAYDAY_DATE_REFERENCE = "PERSONAL_MEMORY_PAYDAY_DATE_REFERENCE"
    PERSONAL_MEMORY_WEDDING_DATE_REFERENCE = "PERSONAL_MEMORY_WEDDING_DATE_REFERENCE"
    PERSONAL_MEMORY_BIRTHDAY_DATE_REFERENCE = "PERSONAL_MEMORY_BIRTHDAY_DATE_REFERENCE"
    PERSONAL_MEMORY_EXAM_DATE_REFERENCE = "PERSONAL_MEMORY_EXAM_DATE_REFERENCE"
    PERSONAL_MEMORY_MATHEXAM_DATE_REFERENCE = "PERSONAL_MEMORY_MATHEXAM_DATE_REFERENCE"
    PERSONAL_MEMORY_OILCHANGE_DATE_REFERENCE = "PERSONAL_MEMORY_OILCHANGE_DATE_REFERENCE"
    PERSONAL_MEMORY_GRADUATION_DATE_REFERENCE = "PERSONAL_MEMORY_GRADUATION_DATE_REFERENCE"

    def visit(
        self,
        personal_unknown_reference: typing.Callable[[], T_Result],
        personal_hotel_reference: typing.Callable[[], T_Result],
        personal_hotel_booking_agent_reference: typing.Callable[[], T_Result],
        personal_restaurant_reference: typing.Callable[[], T_Result],
        personal_restaurant_booking_agent_reference: typing.Callable[[], T_Result],
        personal_parking_reference: typing.Callable[[], T_Result],
        personal_flight_reference: typing.Callable[[], T_Result],
        personal_generic_social_event_reference: typing.Callable[[], T_Result],
        personal_concert_reference: typing.Callable[[], T_Result],
        personal_sports_reference: typing.Callable[[], T_Result],
        personal_movie_reference: typing.Callable[[], T_Result],
        personal_tour_reference: typing.Callable[[], T_Result],
        personal_home_reference: typing.Callable[[], T_Result],
        personal_work_reference: typing.Callable[[], T_Result],
        personal_maps_alias_reference: typing.Callable[[], T_Result],
        personal_contact_reference: typing.Callable[[], T_Result],
        personal_contact_person_reference: typing.Callable[[], T_Result],
        personal_contact_location_reference: typing.Callable[[], T_Result],
        personal_family_member_reference: typing.Callable[[], T_Result],
        personal_contact_birthday_reference: typing.Callable[[], T_Result],
        personal_contact_address_reference: typing.Callable[[], T_Result],
        personal_relationship_reference: typing.Callable[[], T_Result],
        personal_relationship_person_reference: typing.Callable[[], T_Result],
        personal_relationship_location_reference: typing.Callable[[], T_Result],
        personal_memorable_date_reference: typing.Callable[[], T_Result],
        personal_memory_anniversary_date_reference: typing.Callable[[], T_Result],
        personal_memory_payday_date_reference: typing.Callable[[], T_Result],
        personal_memory_wedding_date_reference: typing.Callable[[], T_Result],
        personal_memory_birthday_date_reference: typing.Callable[[], T_Result],
        personal_memory_exam_date_reference: typing.Callable[[], T_Result],
        personal_memory_mathexam_date_reference: typing.Callable[[], T_Result],
        personal_memory_oilchange_date_reference: typing.Callable[[], T_Result],
        personal_memory_graduation_date_reference: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_UNKNOWN_REFERENCE:
            return personal_unknown_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_HOTEL_REFERENCE:
            return personal_hotel_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_HOTEL_BOOKING_AGENT_REFERENCE:
            return personal_hotel_booking_agent_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_RESTAURANT_REFERENCE:
            return personal_restaurant_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_RESTAURANT_BOOKING_AGENT_REFERENCE:
            return personal_restaurant_booking_agent_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_PARKING_REFERENCE:
            return personal_parking_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_FLIGHT_REFERENCE:
            return personal_flight_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_GENERIC_SOCIAL_EVENT_REFERENCE:
            return personal_generic_social_event_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_CONCERT_REFERENCE:
            return personal_concert_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_SPORTS_REFERENCE:
            return personal_sports_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MOVIE_REFERENCE:
            return personal_movie_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_TOUR_REFERENCE:
            return personal_tour_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_HOME_REFERENCE:
            return personal_home_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_WORK_REFERENCE:
            return personal_work_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MAPS_ALIAS_REFERENCE:
            return personal_maps_alias_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_CONTACT_REFERENCE:
            return personal_contact_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_CONTACT_PERSON_REFERENCE:
            return personal_contact_person_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_CONTACT_LOCATION_REFERENCE:
            return personal_contact_location_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_FAMILY_MEMBER_REFERENCE:
            return personal_family_member_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_CONTACT_BIRTHDAY_REFERENCE:
            return personal_contact_birthday_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_CONTACT_ADDRESS_REFERENCE:
            return personal_contact_address_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_RELATIONSHIP_REFERENCE:
            return personal_relationship_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_RELATIONSHIP_PERSON_REFERENCE:
            return personal_relationship_person_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_RELATIONSHIP_LOCATION_REFERENCE:
            return personal_relationship_location_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORABLE_DATE_REFERENCE:
            return personal_memorable_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_ANNIVERSARY_DATE_REFERENCE:
            return personal_memory_anniversary_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_PAYDAY_DATE_REFERENCE:
            return personal_memory_payday_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_WEDDING_DATE_REFERENCE:
            return personal_memory_wedding_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_BIRTHDAY_DATE_REFERENCE:
            return personal_memory_birthday_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_EXAM_DATE_REFERENCE:
            return personal_memory_exam_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_MATHEXAM_DATE_REFERENCE:
            return personal_memory_mathexam_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_OILCHANGE_DATE_REFERENCE:
            return personal_memory_oilchange_date_reference()
        if self is CopleySubreferenceReferencePersonalReferenceTypesItem.PERSONAL_MEMORY_GRADUATION_DATE_REFERENCE:
            return personal_memory_graduation_date_reference()
