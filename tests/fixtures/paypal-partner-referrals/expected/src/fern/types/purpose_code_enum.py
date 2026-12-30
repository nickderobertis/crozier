

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PurposeCodeEnum(enum.StrEnum):
    """
    The purpose code. Required only for India. For more information, see the Reserve Bank Of India web site. Value is:<ul><li><code>P0104</code>. Cross border delivery of goods and services.</li><li><code>P0301</code>. Business related travel purchase.</li><li><code>P0801</code>. Hardware consulting.</li><li><code>P0802</code>. Software consulting.</li><li><code>P0803</code>. Data processing consulting.</li><li><code>P0805</code>. Freelance journalism.</li><li><code>P0806</code>. Other information services.</li><li><code>P0902</code>. Licensing revenues.</li><li><code>P1004</code>. Legal.</li><li><code>P1005</code>. Accounting and tax.</li><li><code>P1006</code>. Business and management consultancy.</li><li><code>P1007</code>. Advertising and market research.</li><li><code>P1008</code>. Research and development.</li><li><code>P1009</code>. Architectural services.</li></ul>
    """

    P0104 = "P0104"
    P0301 = "P0301"
    P0801 = "P0801"
    P0802 = "P0802"
    P0803 = "P0803"
    P0805 = "P0805"
    P0806 = "P0806"
    P0902 = "P0902"
    P1004 = "P1004"
    P1005 = "P1005"
    P1006 = "P1006"
    P1007 = "P1007"
    P1008 = "P1008"
    P1009 = "P1009"

    def visit(
        self,
        p0104: typing.Callable[[], T_Result],
        p0301: typing.Callable[[], T_Result],
        p0801: typing.Callable[[], T_Result],
        p0802: typing.Callable[[], T_Result],
        p0803: typing.Callable[[], T_Result],
        p0805: typing.Callable[[], T_Result],
        p0806: typing.Callable[[], T_Result],
        p0902: typing.Callable[[], T_Result],
        p1004: typing.Callable[[], T_Result],
        p1005: typing.Callable[[], T_Result],
        p1006: typing.Callable[[], T_Result],
        p1007: typing.Callable[[], T_Result],
        p1008: typing.Callable[[], T_Result],
        p1009: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PurposeCodeEnum.P0104:
            return p0104()
        if self is PurposeCodeEnum.P0301:
            return p0301()
        if self is PurposeCodeEnum.P0801:
            return p0801()
        if self is PurposeCodeEnum.P0802:
            return p0802()
        if self is PurposeCodeEnum.P0803:
            return p0803()
        if self is PurposeCodeEnum.P0805:
            return p0805()
        if self is PurposeCodeEnum.P0806:
            return p0806()
        if self is PurposeCodeEnum.P0902:
            return p0902()
        if self is PurposeCodeEnum.P1004:
            return p1004()
        if self is PurposeCodeEnum.P1005:
            return p1005()
        if self is PurposeCodeEnum.P1006:
            return p1006()
        if self is PurposeCodeEnum.P1007:
            return p1007()
        if self is PurposeCodeEnum.P1008:
            return p1008()
        if self is PurposeCodeEnum.P1009:
            return p1009()
