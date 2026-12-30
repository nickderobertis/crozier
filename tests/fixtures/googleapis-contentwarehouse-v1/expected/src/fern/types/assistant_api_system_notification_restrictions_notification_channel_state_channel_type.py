

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType(enum.StrEnum):
    """
    Notification channel type.
    """

    TYPE_UNKNOWN = "TYPE_UNKNOWN"
    TYPE_OPA_PROACTIVE = "TYPE_OPA_PROACTIVE"
    TYPE_OPA_HANDOFF = "TYPE_OPA_HANDOFF"
    TYPE_OPA_MISC = "TYPE_OPA_MISC"
    TYPE_OPA_RECOMMENDATIONS = "TYPE_OPA_RECOMMENDATIONS"
    TYPE_OPA_PRODUCT_UPDATES = "TYPE_OPA_PRODUCT_UPDATES"
    TYPE_OPA_THIRD_PARTY = "TYPE_OPA_THIRD_PARTY"

    def visit(
        self,
        type_unknown: typing.Callable[[], T_Result],
        type_opa_proactive: typing.Callable[[], T_Result],
        type_opa_handoff: typing.Callable[[], T_Result],
        type_opa_misc: typing.Callable[[], T_Result],
        type_opa_recommendations: typing.Callable[[], T_Result],
        type_opa_product_updates: typing.Callable[[], T_Result],
        type_opa_third_party: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType.TYPE_UNKNOWN:
            return type_unknown()
        if self is AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType.TYPE_OPA_PROACTIVE:
            return type_opa_proactive()
        if self is AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType.TYPE_OPA_HANDOFF:
            return type_opa_handoff()
        if self is AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType.TYPE_OPA_MISC:
            return type_opa_misc()
        if (
            self
            is AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType.TYPE_OPA_RECOMMENDATIONS
        ):
            return type_opa_recommendations()
        if (
            self
            is AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType.TYPE_OPA_PRODUCT_UPDATES
        ):
            return type_opa_product_updates()
        if self is AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType.TYPE_OPA_THIRD_PARTY:
            return type_opa_third_party()
