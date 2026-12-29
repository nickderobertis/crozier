

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem(enum.StrEnum):
    UNKNOWN_SUBSCRIPTION = "UNKNOWN_SUBSCRIPTION"
    NO_ACCOUNT_REQUIRED = "NO_ACCOUNT_REQUIRED"
    FREE = "FREE"
    BASIC_SUBSCRIPTION = "BASIC_SUBSCRIPTION"
    PREMIUM_SUBSCRIPTION = "PREMIUM_SUBSCRIPTION"
    PAY_PER_USE = "PAY_PER_USE"

    def visit(
        self,
        unknown_subscription: typing.Callable[[], T_Result],
        no_account_required: typing.Callable[[], T_Result],
        free: typing.Callable[[], T_Result],
        basic_subscription: typing.Callable[[], T_Result],
        premium_subscription: typing.Callable[[], T_Result],
        pay_per_use: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem.UNKNOWN_SUBSCRIPTION:
            return unknown_subscription()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem.NO_ACCOUNT_REQUIRED:
            return no_account_required()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem.FREE:
            return free()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem.BASIC_SUBSCRIPTION:
            return basic_subscription()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem.PREMIUM_SUBSCRIPTION:
            return premium_subscription()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoOfferItem.PAY_PER_USE:
            return pay_per_use()
