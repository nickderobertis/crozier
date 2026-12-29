

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileNodeWithoutDataType(enum.StrEnum):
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
        if self is FileNodeWithoutDataType.DIRECTORY:
            return directory()
        if self is FileNodeWithoutDataType.FILE:
            return file()
        if self is FileNodeWithoutDataType.WORKFLOW:
            return workflow()
        if self is FileNodeWithoutDataType.SERVICE:
            return service()
        if self is FileNodeWithoutDataType.ENDPOINT:
            return endpoint()
        if self is FileNodeWithoutDataType.CONSUMER:
            return consumer()
