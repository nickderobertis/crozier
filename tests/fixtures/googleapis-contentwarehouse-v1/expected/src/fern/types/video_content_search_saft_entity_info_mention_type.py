

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchSaftEntityInfoMentionType(enum.StrEnum):
    """
    SAFT Mention type.
    """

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
        if self is VideoContentSearchSaftEntityInfoMentionType.NAM:
            return nam()
        if self is VideoContentSearchSaftEntityInfoMentionType.NOM:
            return nom()
        if self is VideoContentSearchSaftEntityInfoMentionType.PRE:
            return pre()
        if self is VideoContentSearchSaftEntityInfoMentionType.PRO:
            return pro()
        if self is VideoContentSearchSaftEntityInfoMentionType.CMC:
            return cmc()
        if self is VideoContentSearchSaftEntityInfoMentionType.NRP:
            return nrp()
        if self is VideoContentSearchSaftEntityInfoMentionType.VRB:
            return vrb()
        if self is VideoContentSearchSaftEntityInfoMentionType.IMP:
            return imp()
