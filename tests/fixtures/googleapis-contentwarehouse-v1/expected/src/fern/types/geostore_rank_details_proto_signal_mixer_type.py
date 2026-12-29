

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRankDetailsProtoSignalMixerType(enum.StrEnum):
    """
    The signal mixer that was used to calculate the rank.
    """

    MIXER_INVALID = "MIXER_INVALID"
    MIXER_MISSING = "MIXER_MISSING"
    MIXER_ADDRESS_AREA = "MIXER_ADDRESS_AREA"
    MIXER_ROUTE_SEGMENT_INTERSECTION = "MIXER_ROUTE_SEGMENT_INTERSECTION"
    MIXER_POLITICAL_EUROPA = "MIXER_POLITICAL_EUROPA"
    MIXER_POLITICAL_AREA = "MIXER_POLITICAL_AREA"
    MIXER_POLITICAL = "MIXER_POLITICAL"
    MIXER_COUNTRY_EUROPA = "MIXER_COUNTRY_EUROPA"
    MIXER_COUNTRY_AREA = "MIXER_COUNTRY_AREA"
    MIXER_COUNTRY = "MIXER_COUNTRY"
    MIXER_LOCALITY = "MIXER_LOCALITY"
    MIXER_LOCALITY_GEOWIKI = "MIXER_LOCALITY_GEOWIKI"
    MIXER_LOCALITY_EUROPA = "MIXER_LOCALITY_EUROPA"
    MIXER_LOCALITY_AREA = "MIXER_LOCALITY_AREA"
    MIXER_RIVER = "MIXER_RIVER"
    MIXER_LENGTH_WEBSCORE = "MIXER_LENGTH_WEBSCORE"
    MIXER_SKENERGY = "MIXER_SKENERGY"
    MIXER_GEOCENTRE_GEOCODED_ADDRESS = "MIXER_GEOCENTRE_GEOCODED_ADDRESS"
    MIXER_PLACERANK = "MIXER_PLACERANK"
    MIXER_TRANSIT = "MIXER_TRANSIT"
    MIXER_LOCALITY_EUROPA_AREA = "MIXER_LOCALITY_EUROPA_AREA"
    MIXER_WEBSCORE = "MIXER_WEBSCORE"
    MIXER_LOCALITY_MAPDATA_SCIENCES = "MIXER_LOCALITY_MAPDATA_SCIENCES"
    MIXER_SUBLOCALITY_MAPDATA_SCIENCES = "MIXER_SUBLOCALITY_MAPDATA_SCIENCES"
    MIXER_PEAK = "MIXER_PEAK"
    MIXER_BUILDING = "MIXER_BUILDING"
    MIXER_RESERVATION = "MIXER_RESERVATION"
    MIXER_AIRPORT = "MIXER_AIRPORT"
    MIXER_AREA = "MIXER_AREA"
    MIXER_MANAGER = "MIXER_MANAGER"
    MIXER_TEST1 = "MIXER_TEST_1"
    MIXER_TEST2 = "MIXER_TEST_2"
    MIXER_TEST3 = "MIXER_TEST_3"
    MIXER_TEST4 = "MIXER_TEST_4"
    MIXER_TEST5 = "MIXER_TEST_5"

    def visit(
        self,
        mixer_invalid: typing.Callable[[], T_Result],
        mixer_missing: typing.Callable[[], T_Result],
        mixer_address_area: typing.Callable[[], T_Result],
        mixer_route_segment_intersection: typing.Callable[[], T_Result],
        mixer_political_europa: typing.Callable[[], T_Result],
        mixer_political_area: typing.Callable[[], T_Result],
        mixer_political: typing.Callable[[], T_Result],
        mixer_country_europa: typing.Callable[[], T_Result],
        mixer_country_area: typing.Callable[[], T_Result],
        mixer_country: typing.Callable[[], T_Result],
        mixer_locality: typing.Callable[[], T_Result],
        mixer_locality_geowiki: typing.Callable[[], T_Result],
        mixer_locality_europa: typing.Callable[[], T_Result],
        mixer_locality_area: typing.Callable[[], T_Result],
        mixer_river: typing.Callable[[], T_Result],
        mixer_length_webscore: typing.Callable[[], T_Result],
        mixer_skenergy: typing.Callable[[], T_Result],
        mixer_geocentre_geocoded_address: typing.Callable[[], T_Result],
        mixer_placerank: typing.Callable[[], T_Result],
        mixer_transit: typing.Callable[[], T_Result],
        mixer_locality_europa_area: typing.Callable[[], T_Result],
        mixer_webscore: typing.Callable[[], T_Result],
        mixer_locality_mapdata_sciences: typing.Callable[[], T_Result],
        mixer_sublocality_mapdata_sciences: typing.Callable[[], T_Result],
        mixer_peak: typing.Callable[[], T_Result],
        mixer_building: typing.Callable[[], T_Result],
        mixer_reservation: typing.Callable[[], T_Result],
        mixer_airport: typing.Callable[[], T_Result],
        mixer_area: typing.Callable[[], T_Result],
        mixer_manager: typing.Callable[[], T_Result],
        mixer_test1: typing.Callable[[], T_Result],
        mixer_test2: typing.Callable[[], T_Result],
        mixer_test3: typing.Callable[[], T_Result],
        mixer_test4: typing.Callable[[], T_Result],
        mixer_test5: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_INVALID:
            return mixer_invalid()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_MISSING:
            return mixer_missing()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_ADDRESS_AREA:
            return mixer_address_area()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_ROUTE_SEGMENT_INTERSECTION:
            return mixer_route_segment_intersection()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_POLITICAL_EUROPA:
            return mixer_political_europa()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_POLITICAL_AREA:
            return mixer_political_area()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_POLITICAL:
            return mixer_political()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_COUNTRY_EUROPA:
            return mixer_country_europa()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_COUNTRY_AREA:
            return mixer_country_area()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_COUNTRY:
            return mixer_country()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_LOCALITY:
            return mixer_locality()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_LOCALITY_GEOWIKI:
            return mixer_locality_geowiki()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_LOCALITY_EUROPA:
            return mixer_locality_europa()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_LOCALITY_AREA:
            return mixer_locality_area()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_RIVER:
            return mixer_river()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_LENGTH_WEBSCORE:
            return mixer_length_webscore()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_SKENERGY:
            return mixer_skenergy()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_GEOCENTRE_GEOCODED_ADDRESS:
            return mixer_geocentre_geocoded_address()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_PLACERANK:
            return mixer_placerank()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_TRANSIT:
            return mixer_transit()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_LOCALITY_EUROPA_AREA:
            return mixer_locality_europa_area()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_WEBSCORE:
            return mixer_webscore()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_LOCALITY_MAPDATA_SCIENCES:
            return mixer_locality_mapdata_sciences()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_SUBLOCALITY_MAPDATA_SCIENCES:
            return mixer_sublocality_mapdata_sciences()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_PEAK:
            return mixer_peak()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_BUILDING:
            return mixer_building()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_RESERVATION:
            return mixer_reservation()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_AIRPORT:
            return mixer_airport()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_AREA:
            return mixer_area()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_MANAGER:
            return mixer_manager()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_TEST1:
            return mixer_test1()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_TEST2:
            return mixer_test2()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_TEST3:
            return mixer_test3()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_TEST4:
            return mixer_test4()
        if self is GeostoreRankDetailsProtoSignalMixerType.MIXER_TEST5:
            return mixer_test5()
