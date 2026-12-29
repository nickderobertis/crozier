

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchPolicyRankableSensitivityAttentionalEntityAeOrigin(enum.StrEnum):
    UNKNOWN_ORIGIN = "UNKNOWN_ORIGIN"
    MONASTERY_VERTICAL_DEVELOPER = "MONASTERY_VERTICAL_DEVELOPER"
    ARGUMENT_PROVENANCE = "ARGUMENT_PROVENANCE"

    def visit(
        self,
        unknown_origin: typing.Callable[[], T_Result],
        monastery_vertical_developer: typing.Callable[[], T_Result],
        argument_provenance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchPolicyRankableSensitivityAttentionalEntityAeOrigin.UNKNOWN_ORIGIN:
            return unknown_origin()
        if self is SearchPolicyRankableSensitivityAttentionalEntityAeOrigin.MONASTERY_VERTICAL_DEVELOPER:
            return monastery_vertical_developer()
        if self is SearchPolicyRankableSensitivityAttentionalEntityAeOrigin.ARGUMENT_PROVENANCE:
            return argument_provenance()
