

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudDocumentaiV1DocumentProvenanceType(enum.StrEnum):
    """
    The type of provenance operation.
    """

    OPERATION_TYPE_UNSPECIFIED = "OPERATION_TYPE_UNSPECIFIED"
    ADD = "ADD"
    REMOVE = "REMOVE"
    UPDATE = "UPDATE"
    REPLACE = "REPLACE"
    EVAL_REQUESTED = "EVAL_REQUESTED"
    EVAL_APPROVED = "EVAL_APPROVED"
    EVAL_SKIPPED = "EVAL_SKIPPED"

    def visit(
        self,
        operation_type_unspecified: typing.Callable[[], T_Result],
        add: typing.Callable[[], T_Result],
        remove: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
        eval_requested: typing.Callable[[], T_Result],
        eval_approved: typing.Callable[[], T_Result],
        eval_skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.OPERATION_TYPE_UNSPECIFIED:
            return operation_type_unspecified()
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.ADD:
            return add()
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.REMOVE:
            return remove()
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.UPDATE:
            return update()
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.REPLACE:
            return replace()
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.EVAL_REQUESTED:
            return eval_requested()
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.EVAL_APPROVED:
            return eval_approved()
        if self is GoogleCloudDocumentaiV1DocumentProvenanceType.EVAL_SKIPPED:
            return eval_skipped()
