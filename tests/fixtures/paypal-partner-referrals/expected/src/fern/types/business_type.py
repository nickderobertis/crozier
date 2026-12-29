

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BusinessType(enum.StrEnum):
    """
    The business types classified
    """

    ANY_OTHER_BUSINESS_ENTITY = "ANY_OTHER_BUSINESS_ENTITY"
    ASSOCIATION = "ASSOCIATION"
    CORPORATION = "CORPORATION"
    GENERAL_PARTNERSHIP = "GENERAL_PARTNERSHIP"
    GOVERNMENT = "GOVERNMENT"
    INDIVIDUAL = "INDIVIDUAL"
    LIMITED_LIABILITY_PARTNERSHIP = "LIMITED_LIABILITY_PARTNERSHIP"
    LIMITED_LIABILITY_PROPRIETORS = "LIMITED_LIABILITY_PROPRIETORS"
    LIMITED_LIABILITY_PRIVATE_CORPORATION = "LIMITED_LIABILITY_PRIVATE_CORPORATION"
    LIMITED_PARTNERSHIP = "LIMITED_PARTNERSHIP"
    LIMITED_PARTNERSHIP_PRIVATE_CORPORATION = "LIMITED_PARTNERSHIP_PRIVATE_CORPORATION"
    NONPROFIT = "NONPROFIT"
    ONLY_BUY_OR_SEND_MONEY = "ONLY_BUY_OR_SEND_MONEY"
    OTHER_CORPORATE_BODY = "OTHER_CORPORATE_BODY"
    PARTNERSHIP = "PARTNERSHIP"
    PRIVATE_PARTNERSHIP = "PRIVATE_PARTNERSHIP"
    PROPRIETORSHIP = "PROPRIETORSHIP"
    PROPRIETORSHIP_CRAFTSMAN = "PROPRIETORSHIP_CRAFTSMAN"
    PROPRIETORY_COMPANY = "PROPRIETORY_COMPANY"
    PRIVATE_CORPORATION = "PRIVATE_CORPORATION"
    PUBLIC_COMPANY = "PUBLIC_COMPANY"
    PUBLIC_CORPORATION = "PUBLIC_CORPORATION"
    PUBLIC_PARTNERSHIP = "PUBLIC_PARTNERSHIP"
    REGISTERED_COOPERATIVE = "REGISTERED_COOPERATIVE"

    def visit(
        self,
        any_other_business_entity: typing.Callable[[], T_Result],
        association: typing.Callable[[], T_Result],
        corporation: typing.Callable[[], T_Result],
        general_partnership: typing.Callable[[], T_Result],
        government: typing.Callable[[], T_Result],
        individual: typing.Callable[[], T_Result],
        limited_liability_partnership: typing.Callable[[], T_Result],
        limited_liability_proprietors: typing.Callable[[], T_Result],
        limited_liability_private_corporation: typing.Callable[[], T_Result],
        limited_partnership: typing.Callable[[], T_Result],
        limited_partnership_private_corporation: typing.Callable[[], T_Result],
        nonprofit: typing.Callable[[], T_Result],
        only_buy_or_send_money: typing.Callable[[], T_Result],
        other_corporate_body: typing.Callable[[], T_Result],
        partnership: typing.Callable[[], T_Result],
        private_partnership: typing.Callable[[], T_Result],
        proprietorship: typing.Callable[[], T_Result],
        proprietorship_craftsman: typing.Callable[[], T_Result],
        proprietory_company: typing.Callable[[], T_Result],
        private_corporation: typing.Callable[[], T_Result],
        public_company: typing.Callable[[], T_Result],
        public_corporation: typing.Callable[[], T_Result],
        public_partnership: typing.Callable[[], T_Result],
        registered_cooperative: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BusinessType.ANY_OTHER_BUSINESS_ENTITY:
            return any_other_business_entity()
        if self is BusinessType.ASSOCIATION:
            return association()
        if self is BusinessType.CORPORATION:
            return corporation()
        if self is BusinessType.GENERAL_PARTNERSHIP:
            return general_partnership()
        if self is BusinessType.GOVERNMENT:
            return government()
        if self is BusinessType.INDIVIDUAL:
            return individual()
        if self is BusinessType.LIMITED_LIABILITY_PARTNERSHIP:
            return limited_liability_partnership()
        if self is BusinessType.LIMITED_LIABILITY_PROPRIETORS:
            return limited_liability_proprietors()
        if self is BusinessType.LIMITED_LIABILITY_PRIVATE_CORPORATION:
            return limited_liability_private_corporation()
        if self is BusinessType.LIMITED_PARTNERSHIP:
            return limited_partnership()
        if self is BusinessType.LIMITED_PARTNERSHIP_PRIVATE_CORPORATION:
            return limited_partnership_private_corporation()
        if self is BusinessType.NONPROFIT:
            return nonprofit()
        if self is BusinessType.ONLY_BUY_OR_SEND_MONEY:
            return only_buy_or_send_money()
        if self is BusinessType.OTHER_CORPORATE_BODY:
            return other_corporate_body()
        if self is BusinessType.PARTNERSHIP:
            return partnership()
        if self is BusinessType.PRIVATE_PARTNERSHIP:
            return private_partnership()
        if self is BusinessType.PROPRIETORSHIP:
            return proprietorship()
        if self is BusinessType.PROPRIETORSHIP_CRAFTSMAN:
            return proprietorship_craftsman()
        if self is BusinessType.PROPRIETORY_COMPANY:
            return proprietory_company()
        if self is BusinessType.PRIVATE_CORPORATION:
            return private_corporation()
        if self is BusinessType.PUBLIC_COMPANY:
            return public_company()
        if self is BusinessType.PUBLIC_CORPORATION:
            return public_corporation()
        if self is BusinessType.PUBLIC_PARTNERSHIP:
            return public_partnership()
        if self is BusinessType.REGISTERED_COOPERATIVE:
            return registered_cooperative()
