

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeBeneficiaryBeneficiaryType(enum.StrEnum):
    """
    Specifies the Beneficiary Type. Encoded with allowable values of: 'Activated' - Beneficiary has been added to the beneficiary list using SCA. 'NotActivated' - Beneficiary has been added to the beneficiary list without SCA
    """

    ACTIVATED = "Activated"
    NOT_ACTIVATED = "NotActivated"

    def visit(self, activated: typing.Callable[[], T_Result], not_activated: typing.Callable[[], T_Result]) -> T_Result:
        if self is CbuaeBeneficiaryBeneficiaryType.ACTIVATED:
            return activated()
        if self is CbuaeBeneficiaryBeneficiaryType.NOT_ACTIVATED:
            return not_activated()
