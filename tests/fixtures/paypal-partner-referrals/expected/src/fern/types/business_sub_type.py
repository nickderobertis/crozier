

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BusinessSubType(enum.StrEnum):
    """
    Sub classification of the business type
    """

    ASSO_TYPE_INCORPORATED = "ASSO_TYPE_INCORPORATED"
    ASSO_TYPE_NON_INCORPORATED = "ASSO_TYPE_NON_INCORPORATED"
    GOVT_TYPE_ENTITY = "GOVT_TYPE_ENTITY"
    GOVT_TYPE_EMANATION = "GOVT_TYPE_EMANATION"
    GOVT_TYPE_ESTD_COMM = "GOVT_TYPE_ESTD_COMM"
    GOVT_TYPE_ESTD_FC = "GOVT_TYPE_ESTD_FC"
    GOVT_TYPE_ESTD_ST_TR = "GOVT_TYPE_ESTD_ST_TR"

    def visit(
        self,
        asso_type_incorporated: typing.Callable[[], T_Result],
        asso_type_non_incorporated: typing.Callable[[], T_Result],
        govt_type_entity: typing.Callable[[], T_Result],
        govt_type_emanation: typing.Callable[[], T_Result],
        govt_type_estd_comm: typing.Callable[[], T_Result],
        govt_type_estd_fc: typing.Callable[[], T_Result],
        govt_type_estd_st_tr: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BusinessSubType.ASSO_TYPE_INCORPORATED:
            return asso_type_incorporated()
        if self is BusinessSubType.ASSO_TYPE_NON_INCORPORATED:
            return asso_type_non_incorporated()
        if self is BusinessSubType.GOVT_TYPE_ENTITY:
            return govt_type_entity()
        if self is BusinessSubType.GOVT_TYPE_EMANATION:
            return govt_type_emanation()
        if self is BusinessSubType.GOVT_TYPE_ESTD_COMM:
            return govt_type_estd_comm()
        if self is BusinessSubType.GOVT_TYPE_ESTD_FC:
            return govt_type_estd_fc()
        if self is BusinessSubType.GOVT_TYPE_ESTD_ST_TR:
            return govt_type_estd_st_tr()
