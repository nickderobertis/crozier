

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiDataColumnColumnName(enum.StrEnum):
    """
    The name of the column in CP2 for raw_contact_data.
    """

    UNKNOWN_COLUMN = "UNKNOWN_COLUMN"
    DATA1 = "DATA1"
    DATA2 = "DATA2"
    DATA3 = "DATA3"
    DATA4 = "DATA4"
    DATA5 = "DATA5"
    DATA6 = "DATA6"
    DATA7 = "DATA7"
    DATA8 = "DATA8"
    DATA9 = "DATA9"
    DATA10 = "DATA10"
    DATA11 = "DATA11"
    DATA12 = "DATA12"
    DATA13 = "DATA13"
    DATA14 = "DATA14"

    def visit(
        self,
        unknown_column: typing.Callable[[], T_Result],
        data1: typing.Callable[[], T_Result],
        data2: typing.Callable[[], T_Result],
        data3: typing.Callable[[], T_Result],
        data4: typing.Callable[[], T_Result],
        data5: typing.Callable[[], T_Result],
        data6: typing.Callable[[], T_Result],
        data7: typing.Callable[[], T_Result],
        data8: typing.Callable[[], T_Result],
        data9: typing.Callable[[], T_Result],
        data10: typing.Callable[[], T_Result],
        data11: typing.Callable[[], T_Result],
        data12: typing.Callable[[], T_Result],
        data13: typing.Callable[[], T_Result],
        data14: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiDataColumnColumnName.UNKNOWN_COLUMN:
            return unknown_column()
        if self is SocialGraphApiDataColumnColumnName.DATA1:
            return data1()
        if self is SocialGraphApiDataColumnColumnName.DATA2:
            return data2()
        if self is SocialGraphApiDataColumnColumnName.DATA3:
            return data3()
        if self is SocialGraphApiDataColumnColumnName.DATA4:
            return data4()
        if self is SocialGraphApiDataColumnColumnName.DATA5:
            return data5()
        if self is SocialGraphApiDataColumnColumnName.DATA6:
            return data6()
        if self is SocialGraphApiDataColumnColumnName.DATA7:
            return data7()
        if self is SocialGraphApiDataColumnColumnName.DATA8:
            return data8()
        if self is SocialGraphApiDataColumnColumnName.DATA9:
            return data9()
        if self is SocialGraphApiDataColumnColumnName.DATA10:
            return data10()
        if self is SocialGraphApiDataColumnColumnName.DATA11:
            return data11()
        if self is SocialGraphApiDataColumnColumnName.DATA12:
            return data12()
        if self is SocialGraphApiDataColumnColumnName.DATA13:
            return data13()
        if self is SocialGraphApiDataColumnColumnName.DATA14:
            return data14()
