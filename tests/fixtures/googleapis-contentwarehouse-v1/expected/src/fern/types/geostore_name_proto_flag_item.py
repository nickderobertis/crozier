

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreNameProtoFlagItem(enum.StrEnum):
    FLAG_ANY = "FLAG_ANY"
    FLAG_IN_LOCAL_LANGUAGE = "FLAG_IN_LOCAL_LANGUAGE"
    FLAG_PREFERRED = "FLAG_PREFERRED"
    FLAG_OFFICIAL = "FLAG_OFFICIAL"
    FLAG_OBSCURE = "FLAG_OBSCURE"
    FLAG_ON_SIGNS = "FLAG_ON_SIGNS"
    FLAG_EXIT_NAME_NUMBER = "FLAG_EXIT_NAME_NUMBER"
    FLAG_EXIT_NAME = "FLAG_EXIT_NAME"
    FLAG_INTERCHANGE_NAME = "FLAG_INTERCHANGE_NAME"
    FLAG_EXIT_NUMBER = "FLAG_EXIT_NUMBER"
    FLAG_INTERCHANGE_NUMBER = "FLAG_INTERCHANGE_NUMBER"
    FLAG_TRANSIT_HEADSIGN = "FLAG_TRANSIT_HEADSIGN"
    FLAG_CONNECTS_DIRECTLY = "FLAG_CONNECTS_DIRECTLY"
    FLAG_CONNECTS_INDIRECTLY = "FLAG_CONNECTS_INDIRECTLY"
    FLAG_INTERSECTION_NAME = "FLAG_INTERSECTION_NAME"
    FLAG_VANITY = "FLAG_VANITY"
    FLAG_ROUTE_NUMBER = "FLAG_ROUTE_NUMBER"
    FLAG_COUNTRY_CODE2 = "FLAG_COUNTRY_CODE_2"
    FLAG_ABBREVIATED = "FLAG_ABBREVIATED"
    FLAG_ID = "FLAG_ID"
    FLAG_DESIGNATED_MARKET_AREA_ID = "FLAG_DESIGNATED_MARKET_AREA_ID"
    FLAG_IATA_ID = "FLAG_IATA_ID"
    FLAG_ICAO_ID = "FLAG_ICAO_ID"
    FLAG_ISO31662 = "FLAG_ISO_3166_2"
    FLAG_COUNTRY_SPECIFIC_ID = "FLAG_COUNTRY_SPECIFIC_ID"
    FLAG_LANGUAGE_CODE = "FLAG_LANGUAGE_CODE"
    FLAG_TIMEZONE_ID = "FLAG_TIMEZONE_ID"
    FLAG_PHONE_NUMBER_PREFIX = "FLAG_PHONE_NUMBER_PREFIX"
    FLAG_PHONE_NUMBER_AREA_CODE = "FLAG_PHONE_NUMBER_AREA_CODE"
    FLAG_TRANSLITERATED = "FLAG_TRANSLITERATED"
    FLAG_NOT_ON_SIGNS = "FLAG_NOT_ON_SIGNS"
    FLAG_NOT_IN_LOCAL_LANGUAGE = "FLAG_NOT_IN_LOCAL_LANGUAGE"
    FLAG_ROUNDABOUT_ROUTE = "FLAG_ROUNDABOUT_ROUTE"
    FLAG_NEVER_DISPLAY = "FLAG_NEVER_DISPLAY"
    FLAG_BICYCLE_ROUTE = "FLAG_BICYCLE_ROUTE"
    FLAG_MACHINE_GENERATED = "FLAG_MACHINE_GENERATED"
    FLAG_SUSPICIOUS = "FLAG_SUSPICIOUS"

    def visit(
        self,
        flag_any: typing.Callable[[], T_Result],
        flag_in_local_language: typing.Callable[[], T_Result],
        flag_preferred: typing.Callable[[], T_Result],
        flag_official: typing.Callable[[], T_Result],
        flag_obscure: typing.Callable[[], T_Result],
        flag_on_signs: typing.Callable[[], T_Result],
        flag_exit_name_number: typing.Callable[[], T_Result],
        flag_exit_name: typing.Callable[[], T_Result],
        flag_interchange_name: typing.Callable[[], T_Result],
        flag_exit_number: typing.Callable[[], T_Result],
        flag_interchange_number: typing.Callable[[], T_Result],
        flag_transit_headsign: typing.Callable[[], T_Result],
        flag_connects_directly: typing.Callable[[], T_Result],
        flag_connects_indirectly: typing.Callable[[], T_Result],
        flag_intersection_name: typing.Callable[[], T_Result],
        flag_vanity: typing.Callable[[], T_Result],
        flag_route_number: typing.Callable[[], T_Result],
        flag_country_code2: typing.Callable[[], T_Result],
        flag_abbreviated: typing.Callable[[], T_Result],
        flag_id: typing.Callable[[], T_Result],
        flag_designated_market_area_id: typing.Callable[[], T_Result],
        flag_iata_id: typing.Callable[[], T_Result],
        flag_icao_id: typing.Callable[[], T_Result],
        flag_iso31662: typing.Callable[[], T_Result],
        flag_country_specific_id: typing.Callable[[], T_Result],
        flag_language_code: typing.Callable[[], T_Result],
        flag_timezone_id: typing.Callable[[], T_Result],
        flag_phone_number_prefix: typing.Callable[[], T_Result],
        flag_phone_number_area_code: typing.Callable[[], T_Result],
        flag_transliterated: typing.Callable[[], T_Result],
        flag_not_on_signs: typing.Callable[[], T_Result],
        flag_not_in_local_language: typing.Callable[[], T_Result],
        flag_roundabout_route: typing.Callable[[], T_Result],
        flag_never_display: typing.Callable[[], T_Result],
        flag_bicycle_route: typing.Callable[[], T_Result],
        flag_machine_generated: typing.Callable[[], T_Result],
        flag_suspicious: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreNameProtoFlagItem.FLAG_ANY:
            return flag_any()
        if self is GeostoreNameProtoFlagItem.FLAG_IN_LOCAL_LANGUAGE:
            return flag_in_local_language()
        if self is GeostoreNameProtoFlagItem.FLAG_PREFERRED:
            return flag_preferred()
        if self is GeostoreNameProtoFlagItem.FLAG_OFFICIAL:
            return flag_official()
        if self is GeostoreNameProtoFlagItem.FLAG_OBSCURE:
            return flag_obscure()
        if self is GeostoreNameProtoFlagItem.FLAG_ON_SIGNS:
            return flag_on_signs()
        if self is GeostoreNameProtoFlagItem.FLAG_EXIT_NAME_NUMBER:
            return flag_exit_name_number()
        if self is GeostoreNameProtoFlagItem.FLAG_EXIT_NAME:
            return flag_exit_name()
        if self is GeostoreNameProtoFlagItem.FLAG_INTERCHANGE_NAME:
            return flag_interchange_name()
        if self is GeostoreNameProtoFlagItem.FLAG_EXIT_NUMBER:
            return flag_exit_number()
        if self is GeostoreNameProtoFlagItem.FLAG_INTERCHANGE_NUMBER:
            return flag_interchange_number()
        if self is GeostoreNameProtoFlagItem.FLAG_TRANSIT_HEADSIGN:
            return flag_transit_headsign()
        if self is GeostoreNameProtoFlagItem.FLAG_CONNECTS_DIRECTLY:
            return flag_connects_directly()
        if self is GeostoreNameProtoFlagItem.FLAG_CONNECTS_INDIRECTLY:
            return flag_connects_indirectly()
        if self is GeostoreNameProtoFlagItem.FLAG_INTERSECTION_NAME:
            return flag_intersection_name()
        if self is GeostoreNameProtoFlagItem.FLAG_VANITY:
            return flag_vanity()
        if self is GeostoreNameProtoFlagItem.FLAG_ROUTE_NUMBER:
            return flag_route_number()
        if self is GeostoreNameProtoFlagItem.FLAG_COUNTRY_CODE2:
            return flag_country_code2()
        if self is GeostoreNameProtoFlagItem.FLAG_ABBREVIATED:
            return flag_abbreviated()
        if self is GeostoreNameProtoFlagItem.FLAG_ID:
            return flag_id()
        if self is GeostoreNameProtoFlagItem.FLAG_DESIGNATED_MARKET_AREA_ID:
            return flag_designated_market_area_id()
        if self is GeostoreNameProtoFlagItem.FLAG_IATA_ID:
            return flag_iata_id()
        if self is GeostoreNameProtoFlagItem.FLAG_ICAO_ID:
            return flag_icao_id()
        if self is GeostoreNameProtoFlagItem.FLAG_ISO31662:
            return flag_iso31662()
        if self is GeostoreNameProtoFlagItem.FLAG_COUNTRY_SPECIFIC_ID:
            return flag_country_specific_id()
        if self is GeostoreNameProtoFlagItem.FLAG_LANGUAGE_CODE:
            return flag_language_code()
        if self is GeostoreNameProtoFlagItem.FLAG_TIMEZONE_ID:
            return flag_timezone_id()
        if self is GeostoreNameProtoFlagItem.FLAG_PHONE_NUMBER_PREFIX:
            return flag_phone_number_prefix()
        if self is GeostoreNameProtoFlagItem.FLAG_PHONE_NUMBER_AREA_CODE:
            return flag_phone_number_area_code()
        if self is GeostoreNameProtoFlagItem.FLAG_TRANSLITERATED:
            return flag_transliterated()
        if self is GeostoreNameProtoFlagItem.FLAG_NOT_ON_SIGNS:
            return flag_not_on_signs()
        if self is GeostoreNameProtoFlagItem.FLAG_NOT_IN_LOCAL_LANGUAGE:
            return flag_not_in_local_language()
        if self is GeostoreNameProtoFlagItem.FLAG_ROUNDABOUT_ROUTE:
            return flag_roundabout_route()
        if self is GeostoreNameProtoFlagItem.FLAG_NEVER_DISPLAY:
            return flag_never_display()
        if self is GeostoreNameProtoFlagItem.FLAG_BICYCLE_ROUTE:
            return flag_bicycle_route()
        if self is GeostoreNameProtoFlagItem.FLAG_MACHINE_GENERATED:
            return flag_machine_generated()
        if self is GeostoreNameProtoFlagItem.FLAG_SUSPICIOUS:
            return flag_suspicious()
