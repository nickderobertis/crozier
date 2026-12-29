

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetResourceInfoRequestResourceType(enum.StrEnum):
    LWM2M_MODEL = "lwm2m_model"
    JKS = "jks"
    PKCS12 = "pkcs_12"
    JS_MODULE = "js_module"
    DASHBOARD = "dashboard"

    def visit(
        self,
        lwm2m_model: typing.Callable[[], T_Result],
        jks: typing.Callable[[], T_Result],
        pkcs12: typing.Callable[[], T_Result],
        js_module: typing.Callable[[], T_Result],
        dashboard: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetResourceInfoRequestResourceType.LWM2M_MODEL:
            return lwm2m_model()
        if self is GetResourceInfoRequestResourceType.JKS:
            return jks()
        if self is GetResourceInfoRequestResourceType.PKCS12:
            return pkcs12()
        if self is GetResourceInfoRequestResourceType.JS_MODULE:
            return js_module()
        if self is GetResourceInfoRequestResourceType.DASHBOARD:
            return dashboard()
