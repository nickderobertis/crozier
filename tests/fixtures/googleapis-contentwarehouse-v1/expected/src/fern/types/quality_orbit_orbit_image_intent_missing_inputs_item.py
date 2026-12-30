

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityOrbitOrbitImageIntentMissingInputsItem(enum.StrEnum):
    UNSPECIFIED_INPUT = "UNSPECIFIED_INPUT"
    IMAGE_INPUT = "IMAGE_INPUT"
    IMAGE_DOC_INFO_INPUT = "IMAGE_DOC_INFO_INPUT"

    def visit(
        self,
        unspecified_input: typing.Callable[[], T_Result],
        image_input: typing.Callable[[], T_Result],
        image_doc_info_input: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityOrbitOrbitImageIntentMissingInputsItem.UNSPECIFIED_INPUT:
            return unspecified_input()
        if self is QualityOrbitOrbitImageIntentMissingInputsItem.IMAGE_INPUT:
            return image_input()
        if self is QualityOrbitOrbitImageIntentMissingInputsItem.IMAGE_DOC_INFO_INPUT:
            return image_doc_info_input()
