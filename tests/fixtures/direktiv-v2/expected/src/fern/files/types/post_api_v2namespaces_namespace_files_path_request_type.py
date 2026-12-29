

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiV2NamespacesNamespaceFilesPathRequestType(enum.StrEnum):
    """
    type of the node
    """

    DIRECTORY = "directory"
    FILE = "file"
    WORKFLOW = "workflow"
    SERVICE = "service"
    ENDPOINT = "endpoint"
    CONSUMER = "consumer"

    def visit(
        self,
        directory: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        workflow: typing.Callable[[], T_Result],
        service: typing.Callable[[], T_Result],
        endpoint: typing.Callable[[], T_Result],
        consumer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostApiV2NamespacesNamespaceFilesPathRequestType.DIRECTORY:
            return directory()
        if self is PostApiV2NamespacesNamespaceFilesPathRequestType.FILE:
            return file()
        if self is PostApiV2NamespacesNamespaceFilesPathRequestType.WORKFLOW:
            return workflow()
        if self is PostApiV2NamespacesNamespaceFilesPathRequestType.SERVICE:
            return service()
        if self is PostApiV2NamespacesNamespaceFilesPathRequestType.ENDPOINT:
            return endpoint()
        if self is PostApiV2NamespacesNamespaceFilesPathRequestType.CONSUMER:
            return consumer()
