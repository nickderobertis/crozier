

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TbResourceInfoResourceType(enum.StrEnum):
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
        if self is TbResourceInfoResourceType.LWM2M_MODEL:
            return lwm2m_model()
        if self is TbResourceInfoResourceType.JKS:
            return jks()
        if self is TbResourceInfoResourceType.PKCS12:
            return pkcs12()
        if self is TbResourceInfoResourceType.JS_MODULE:
            return js_module()
        if self is TbResourceInfoResourceType.IMAGE:
            return image()
        if self is TbResourceInfoResourceType.DASHBOARD:
            return dashboard()
        if self is TbResourceInfoResourceType.GENERAL:
            return general()
