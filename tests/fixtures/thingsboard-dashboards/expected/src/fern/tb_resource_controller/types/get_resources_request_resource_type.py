

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetResourcesRequestResourceType(enum.StrEnum):
    LWM2M_MODEL = "LWM2M_MODEL"
    JKS = "JKS"
    PKCS12 = "PKCS_12"
    JS_MODULE = "JS_MODULE"

    def visit(
        self,
        lwm2m_model: typing.Callable[[], T_Result],
        jks: typing.Callable[[], T_Result],
        pkcs12: typing.Callable[[], T_Result],
        js_module: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetResourcesRequestResourceType.LWM2M_MODEL:
            return lwm2m_model()
        if self is GetResourcesRequestResourceType.JKS:
            return jks()
        if self is GetResourcesRequestResourceType.PKCS12:
            return pkcs12()
        if self is GetResourcesRequestResourceType.JS_MODULE:
            return js_module()
