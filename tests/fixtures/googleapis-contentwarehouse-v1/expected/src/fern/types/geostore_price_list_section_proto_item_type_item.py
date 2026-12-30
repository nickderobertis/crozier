

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePriceListSectionProtoItemTypeItem(enum.StrEnum):
    TYPE_ANY = "TYPE_ANY"
    TYPE_FOOD = "TYPE_FOOD"
    TYPE_SERVICE = "TYPE_SERVICE"
    TYPE_PRODUCT = "TYPE_PRODUCT"
    TYPE_JOB = "TYPE_JOB"
    TYPE3P_JOB = "TYPE_3P_JOB"

    def visit(
        self,
        type_any: typing.Callable[[], T_Result],
        type_food: typing.Callable[[], T_Result],
        type_service: typing.Callable[[], T_Result],
        type_product: typing.Callable[[], T_Result],
        type_job: typing.Callable[[], T_Result],
        type3p_job: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePriceListSectionProtoItemTypeItem.TYPE_ANY:
            return type_any()
        if self is GeostorePriceListSectionProtoItemTypeItem.TYPE_FOOD:
            return type_food()
        if self is GeostorePriceListSectionProtoItemTypeItem.TYPE_SERVICE:
            return type_service()
        if self is GeostorePriceListSectionProtoItemTypeItem.TYPE_PRODUCT:
            return type_product()
        if self is GeostorePriceListSectionProtoItemTypeItem.TYPE_JOB:
            return type_job()
        if self is GeostorePriceListSectionProtoItemTypeItem.TYPE3P_JOB:
            return type3p_job()
