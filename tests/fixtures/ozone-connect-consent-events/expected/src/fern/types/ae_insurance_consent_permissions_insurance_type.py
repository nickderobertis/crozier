

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeInsuranceConsentPermissionsInsuranceType(enum.StrEnum):
    """
    The insurance sector to which the permissions relate.
    """

    EMPLOYMENT = "Employment"
    HEALTH = "Health"
    HOME = "Home"
    LIFE = "Life"
    MOTOR = "Motor"
    RENTERS = "Renters"
    TRAVEL = "Travel"

    def visit(
        self,
        employment: typing.Callable[[], T_Result],
        health: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
        life: typing.Callable[[], T_Result],
        motor: typing.Callable[[], T_Result],
        renters: typing.Callable[[], T_Result],
        travel: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeInsuranceConsentPermissionsInsuranceType.EMPLOYMENT:
            return employment()
        if self is AeInsuranceConsentPermissionsInsuranceType.HEALTH:
            return health()
        if self is AeInsuranceConsentPermissionsInsuranceType.HOME:
            return home()
        if self is AeInsuranceConsentPermissionsInsuranceType.LIFE:
            return life()
        if self is AeInsuranceConsentPermissionsInsuranceType.MOTOR:
            return motor()
        if self is AeInsuranceConsentPermissionsInsuranceType.RENTERS:
            return renters()
        if self is AeInsuranceConsentPermissionsInsuranceType.TRAVEL:
            return travel()
