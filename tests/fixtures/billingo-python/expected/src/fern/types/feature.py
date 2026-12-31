

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Feature(enum.StrEnum):
    API_LIMIT_BASIC = "api_limit_basic"
    API_LIMIT_PRO = "api_limit_pro"
    API_LIMIT_STANDARD = "api_limit_standard"
    BANKSYNC_PLUS = "banksync_plus"
    CAMPAIGN_MANAGER_BASIC = "campaign_manager_basic"
    CAMPAIGN_MANAGER_STANDARD = "campaign_manager_standard"
    CEGINFO_ENTERPRISE = "ceginfo_enterprise"
    CEGINFO_PRO = "ceginfo_pro"
    CEGINFO_STANDARD = "ceginfo_standard"
    INNOVATOR = "innovator"
    LIMIT_INCREASE = "limit_increase"
    MASTER = "master"
    PARTNERMONITOR_BASIC = "partnermonitor_basic"
    PARTNERMONITOR_PRO = "partnermonitor_pro"
    PARTNERMONITOR_STANDARD = "partnermonitor_standard"
    SOFTPOS = "softpos"
    SUBSCRIPTION_BASIC = "subscription_basic"
    SUBSCRIPTION_PRO = "subscription_pro"
    SUBSCRIPTION_STANDARD = "subscription_standard"
    TENDERMONITOR_STANDARD = "tendermonitor_standard"
    TENDERMONITOR_VIP = "tendermonitor_vip"
    WHITELABEL = "whitelabel"

    def visit(
        self,
        api_limit_basic: typing.Callable[[], T_Result],
        api_limit_pro: typing.Callable[[], T_Result],
        api_limit_standard: typing.Callable[[], T_Result],
        banksync_plus: typing.Callable[[], T_Result],
        campaign_manager_basic: typing.Callable[[], T_Result],
        campaign_manager_standard: typing.Callable[[], T_Result],
        ceginfo_enterprise: typing.Callable[[], T_Result],
        ceginfo_pro: typing.Callable[[], T_Result],
        ceginfo_standard: typing.Callable[[], T_Result],
        innovator: typing.Callable[[], T_Result],
        limit_increase: typing.Callable[[], T_Result],
        master: typing.Callable[[], T_Result],
        partnermonitor_basic: typing.Callable[[], T_Result],
        partnermonitor_pro: typing.Callable[[], T_Result],
        partnermonitor_standard: typing.Callable[[], T_Result],
        softpos: typing.Callable[[], T_Result],
        subscription_basic: typing.Callable[[], T_Result],
        subscription_pro: typing.Callable[[], T_Result],
        subscription_standard: typing.Callable[[], T_Result],
        tendermonitor_standard: typing.Callable[[], T_Result],
        tendermonitor_vip: typing.Callable[[], T_Result],
        whitelabel: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Feature.API_LIMIT_BASIC:
            return api_limit_basic()
        if self is Feature.API_LIMIT_PRO:
            return api_limit_pro()
        if self is Feature.API_LIMIT_STANDARD:
            return api_limit_standard()
        if self is Feature.BANKSYNC_PLUS:
            return banksync_plus()
        if self is Feature.CAMPAIGN_MANAGER_BASIC:
            return campaign_manager_basic()
        if self is Feature.CAMPAIGN_MANAGER_STANDARD:
            return campaign_manager_standard()
        if self is Feature.CEGINFO_ENTERPRISE:
            return ceginfo_enterprise()
        if self is Feature.CEGINFO_PRO:
            return ceginfo_pro()
        if self is Feature.CEGINFO_STANDARD:
            return ceginfo_standard()
        if self is Feature.INNOVATOR:
            return innovator()
        if self is Feature.LIMIT_INCREASE:
            return limit_increase()
        if self is Feature.MASTER:
            return master()
        if self is Feature.PARTNERMONITOR_BASIC:
            return partnermonitor_basic()
        if self is Feature.PARTNERMONITOR_PRO:
            return partnermonitor_pro()
        if self is Feature.PARTNERMONITOR_STANDARD:
            return partnermonitor_standard()
        if self is Feature.SOFTPOS:
            return softpos()
        if self is Feature.SUBSCRIPTION_BASIC:
            return subscription_basic()
        if self is Feature.SUBSCRIPTION_PRO:
            return subscription_pro()
        if self is Feature.SUBSCRIPTION_STANDARD:
            return subscription_standard()
        if self is Feature.TENDERMONITOR_STANDARD:
            return tendermonitor_standard()
        if self is Feature.TENDERMONITOR_VIP:
            return tendermonitor_vip()
        if self is Feature.WHITELABEL:
            return whitelabel()
