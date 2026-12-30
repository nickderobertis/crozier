

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftMentionType(enum.StrEnum):
    NAM = "NAM"
    NOM = "NOM"
    PRE = "PRE"
    PRO = "PRO"
    CMC = "CMC"
    NRP = "NRP"
    VRB = "VRB"
    IMP = "IMP"

    def visit(
        self,
        nam: typing.Callable[[], T_Result],
        nom: typing.Callable[[], T_Result],
        pre: typing.Callable[[], T_Result],
        pro: typing.Callable[[], T_Result],
        cmc: typing.Callable[[], T_Result],
        nrp: typing.Callable[[], T_Result],
        vrb: typing.Callable[[], T_Result],
        imp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftMentionType.NAM:
            return nam()
        if self is NlpSaftMentionType.NOM:
            return nom()
        if self is NlpSaftMentionType.PRE:
            return pre()
        if self is NlpSaftMentionType.PRO:
            return pro()
        if self is NlpSaftMentionType.CMC:
            return cmc()
        if self is NlpSaftMentionType.NRP:
            return nrp()
        if self is NlpSaftMentionType.VRB:
            return vrb()
        if self is NlpSaftMentionType.IMP:
            return imp()
