

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LensDiscoveryStylePersonAttributesPredictedAgeBucket(enum.StrEnum):
    """
    Bucketed version of the predicted age.
    """

    PERSON_AGE_UNKNOWN = "PERSON_AGE_UNKNOWN"
    PERSON_AGE_YOUNG_ADULT = "PERSON_AGE_YOUNG_ADULT"
    PERSON_AGE2029 = "PERSON_AGE_20_29"
    PERSON_AGE3049 = "PERSON_AGE_30_49"
    PERSON_AGE5064 = "PERSON_AGE_50_64"
    PERSON_AGE6574 = "PERSON_AGE_65_74"
    PERSON_AGE_ABOVE75 = "PERSON_AGE_ABOVE_75"

    def visit(
        self,
        person_age_unknown: typing.Callable[[], T_Result],
        person_age_young_adult: typing.Callable[[], T_Result],
        person_age2029: typing.Callable[[], T_Result],
        person_age3049: typing.Callable[[], T_Result],
        person_age5064: typing.Callable[[], T_Result],
        person_age6574: typing.Callable[[], T_Result],
        person_age_above75: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LensDiscoveryStylePersonAttributesPredictedAgeBucket.PERSON_AGE_UNKNOWN:
            return person_age_unknown()
        if self is LensDiscoveryStylePersonAttributesPredictedAgeBucket.PERSON_AGE_YOUNG_ADULT:
            return person_age_young_adult()
        if self is LensDiscoveryStylePersonAttributesPredictedAgeBucket.PERSON_AGE2029:
            return person_age2029()
        if self is LensDiscoveryStylePersonAttributesPredictedAgeBucket.PERSON_AGE3049:
            return person_age3049()
        if self is LensDiscoveryStylePersonAttributesPredictedAgeBucket.PERSON_AGE5064:
            return person_age5064()
        if self is LensDiscoveryStylePersonAttributesPredictedAgeBucket.PERSON_AGE6574:
            return person_age6574()
        if self is LensDiscoveryStylePersonAttributesPredictedAgeBucket.PERSON_AGE_ABOVE75:
            return person_age_above75()
