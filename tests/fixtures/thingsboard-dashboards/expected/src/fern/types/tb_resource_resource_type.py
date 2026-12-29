

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TbResourceResourceType(enum.StrEnum):
    """
    Resource type.
    """

    LWM2M_MODEL = "LWM2M_MODEL"
    JKS = "JKS"
    PKCS12 = "PKCS_12"
    JS_MODULE = "JS_MODULE"
    IMAGE = "IMAGE"
    DASHBOARD = "DASHBOARD"
    GENERAL = "GENERAL"

    def visit(
        self,
        lwm2m_model: typing.Callable[[], T_Result],
        jks: typing.Callable[[], T_Result],
        pkcs12: typing.Callable[[], T_Result],
        js_module: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        dashboard: typing.Callable[[], T_Result],
        general: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TbResourceResourceType.LWM2M_MODEL:
            return lwm2m_model()
        if self is TbResourceResourceType.JKS:
            return jks()
        if self is TbResourceResourceType.PKCS12:
            return pkcs12()
        if self is TbResourceResourceType.JS_MODULE:
            return js_module()
        if self is TbResourceResourceType.IMAGE:
            return image()
        if self is TbResourceResourceType.DASHBOARD:
            return dashboard()
        if self is TbResourceResourceType.GENERAL:
            return general()
