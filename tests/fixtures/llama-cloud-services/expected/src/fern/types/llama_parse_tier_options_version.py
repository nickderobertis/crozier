

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LlamaParseTierOptionsVersion(enum.StrEnum):
    """
    Version of the tier configuration
    """

    TWO_THOUSAND_TWENTY_FIVE1118 = "2025-11-18"
    LATEST = "latest"

    def visit(
        self, two_thousand_twenty_five1118: typing.Callable[[], T_Result], latest: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is LlamaParseTierOptionsVersion.TWO_THOUSAND_TWENTY_FIVE1118:
            return two_thousand_twenty_five1118()
        if self is LlamaParseTierOptionsVersion.LATEST:
            return latest()
