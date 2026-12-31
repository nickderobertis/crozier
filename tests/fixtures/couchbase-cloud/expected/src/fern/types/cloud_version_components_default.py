

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudVersionComponentsDefault(enum.StrEnum):
    KUBERNETES_VERSION = "kubernetesVersion"
    CB_SERVER_VERSION = "cbServerVersion"
    OPERATOR_VERSION = "operatorVersion"
    COMPONENT_VERSION = "componentVersion"
    NODE_IMAGE_VERSION = "nodeImageVersion"
    QUICKSTART_VERSION = "quickstartVersion"
    BOOTSTRAP_FUNCTION_VERSION = "bootstrapFunctionVersion"

    def visit(
        self,
        kubernetes_version: typing.Callable[[], T_Result],
        cb_server_version: typing.Callable[[], T_Result],
        operator_version: typing.Callable[[], T_Result],
        component_version: typing.Callable[[], T_Result],
        node_image_version: typing.Callable[[], T_Result],
        quickstart_version: typing.Callable[[], T_Result],
        bootstrap_function_version: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudVersionComponentsDefault.KUBERNETES_VERSION:
            return kubernetes_version()
        if self is CloudVersionComponentsDefault.CB_SERVER_VERSION:
            return cb_server_version()
        if self is CloudVersionComponentsDefault.OPERATOR_VERSION:
            return operator_version()
        if self is CloudVersionComponentsDefault.COMPONENT_VERSION:
            return component_version()
        if self is CloudVersionComponentsDefault.NODE_IMAGE_VERSION:
            return node_image_version()
        if self is CloudVersionComponentsDefault.QUICKSTART_VERSION:
            return quickstart_version()
        if self is CloudVersionComponentsDefault.BOOTSTRAP_FUNCTION_VERSION:
            return bootstrap_function_version()
