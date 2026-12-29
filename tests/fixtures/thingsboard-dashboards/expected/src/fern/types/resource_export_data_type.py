

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceExportDataType(enum.StrEnum):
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
        if self is ResourceExportDataType.LWM2M_MODEL:
            return lwm2m_model()
        if self is ResourceExportDataType.JKS:
            return jks()
        if self is ResourceExportDataType.PKCS12:
            return pkcs12()
        if self is ResourceExportDataType.JS_MODULE:
            return js_module()
        if self is ResourceExportDataType.IMAGE:
            return image()
        if self is ResourceExportDataType.DASHBOARD:
            return dashboard()
        if self is ResourceExportDataType.GENERAL:
            return general()
