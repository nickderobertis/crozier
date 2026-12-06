

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertCategory(enum.StrEnum):
    """
    The code denoting the category of the subject event of the alert message.
    """

    MET = "Met"
    GEO = "Geo"
    SAFETY = "Safety"
    SECURITY = "Security"
    RESCUE = "Rescue"
    FIRE = "Fire"
    HEALTH = "Health"
    ENV = "Env"
    TRANSPORT = "Transport"
    INFRA = "Infra"
    CBRNE = "CBRNE"
    OTHER = "Other"

    def visit(
        self,
        met: typing.Callable[[], T_Result],
        geo: typing.Callable[[], T_Result],
        safety: typing.Callable[[], T_Result],
        security: typing.Callable[[], T_Result],
        rescue: typing.Callable[[], T_Result],
        fire: typing.Callable[[], T_Result],
        health: typing.Callable[[], T_Result],
        env: typing.Callable[[], T_Result],
        transport: typing.Callable[[], T_Result],
        infra: typing.Callable[[], T_Result],
        cbrne: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertCategory.MET:
            return met()
        if self is AlertCategory.GEO:
            return geo()
        if self is AlertCategory.SAFETY:
            return safety()
        if self is AlertCategory.SECURITY:
            return security()
        if self is AlertCategory.RESCUE:
            return rescue()
        if self is AlertCategory.FIRE:
            return fire()
        if self is AlertCategory.HEALTH:
            return health()
        if self is AlertCategory.ENV:
            return env()
        if self is AlertCategory.TRANSPORT:
            return transport()
        if self is AlertCategory.INFRA:
            return infra()
        if self is AlertCategory.CBRNE:
            return cbrne()
        if self is AlertCategory.OTHER:
            return other()
