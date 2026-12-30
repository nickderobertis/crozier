

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalLocationConstraintVaccineType(enum.StrEnum):
    """
    Used for vaccine refinement: go/covid-vaccine-refinement.
    """

    UNKNOWN_VACCINE_TYPE = "UNKNOWN_VACCINE_TYPE"
    COVAXIN = "COVAXIN"
    JOHNSON_AND_JOHNSON = "JOHNSON_AND_JOHNSON"
    MODERNA = "MODERNA"
    OXFORD_ASTRAZENECA = "OXFORD_ASTRAZENECA"
    PFIZER = "PFIZER"
    SPUTNIK = "SPUTNIK"
    ZYCOV_D = "ZYCOV_D"
    COVISHIELD = "COVISHIELD"
    CORBEVAX = "CORBEVAX"
    PFIZER_BOOSTER = "PFIZER_BOOSTER"
    MODERNA_BOOSTER = "MODERNA_BOOSTER"

    def visit(
        self,
        unknown_vaccine_type: typing.Callable[[], T_Result],
        covaxin: typing.Callable[[], T_Result],
        johnson_and_johnson: typing.Callable[[], T_Result],
        moderna: typing.Callable[[], T_Result],
        oxford_astrazeneca: typing.Callable[[], T_Result],
        pfizer: typing.Callable[[], T_Result],
        sputnik: typing.Callable[[], T_Result],
        zycov_d: typing.Callable[[], T_Result],
        covishield: typing.Callable[[], T_Result],
        corbevax: typing.Callable[[], T_Result],
        pfizer_booster: typing.Callable[[], T_Result],
        moderna_booster: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.UNKNOWN_VACCINE_TYPE:
            return unknown_vaccine_type()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.COVAXIN:
            return covaxin()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.JOHNSON_AND_JOHNSON:
            return johnson_and_johnson()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.MODERNA:
            return moderna()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.OXFORD_ASTRAZENECA:
            return oxford_astrazeneca()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.PFIZER:
            return pfizer()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.SPUTNIK:
            return sputnik()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.ZYCOV_D:
            return zycov_d()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.COVISHIELD:
            return covishield()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.CORBEVAX:
            return corbevax()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.PFIZER_BOOSTER:
            return pfizer_booster()
        if self is NlpSemanticParsingLocalLocationConstraintVaccineType.MODERNA_BOOSTER:
            return moderna_booster()
