

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RotImageError(enum.StrEnum):
    UNCHECKED = "unchecked"
    FIRST_PAGE_ERASED = "first_page_erased"
    PARTIALLY_PROGRAMMED = "partially_programmed"
    INVALID_LENGTH = "invalid_length"
    HEADER_NOT_PROGRAMMED = "header_not_programmed"
    BOOTLOADER_TOO_SMALL = "bootloader_too_small"
    BAD_MAGIC = "bad_magic"
    HEADER_IMAGE_SIZE = "header_image_size"
    UNALIGNED_LENGTH = "unaligned_length"
    UNSUPPORTED_TYPE = "unsupported_type"
    RESET_VECTOR_NOT_THUMB2 = "reset_vector_not_thumb2"
    RESET_VECTOR = "reset_vector"
    SIGNATURE = "signature"

    def visit(
        self,
        unchecked: typing.Callable[[], T_Result],
        first_page_erased: typing.Callable[[], T_Result],
        partially_programmed: typing.Callable[[], T_Result],
        invalid_length: typing.Callable[[], T_Result],
        header_not_programmed: typing.Callable[[], T_Result],
        bootloader_too_small: typing.Callable[[], T_Result],
        bad_magic: typing.Callable[[], T_Result],
        header_image_size: typing.Callable[[], T_Result],
        unaligned_length: typing.Callable[[], T_Result],
        unsupported_type: typing.Callable[[], T_Result],
        reset_vector_not_thumb2: typing.Callable[[], T_Result],
        reset_vector: typing.Callable[[], T_Result],
        signature: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RotImageError.UNCHECKED:
            return unchecked()
        if self is RotImageError.FIRST_PAGE_ERASED:
            return first_page_erased()
        if self is RotImageError.PARTIALLY_PROGRAMMED:
            return partially_programmed()
        if self is RotImageError.INVALID_LENGTH:
            return invalid_length()
        if self is RotImageError.HEADER_NOT_PROGRAMMED:
            return header_not_programmed()
        if self is RotImageError.BOOTLOADER_TOO_SMALL:
            return bootloader_too_small()
        if self is RotImageError.BAD_MAGIC:
            return bad_magic()
        if self is RotImageError.HEADER_IMAGE_SIZE:
            return header_image_size()
        if self is RotImageError.UNALIGNED_LENGTH:
            return unaligned_length()
        if self is RotImageError.UNSUPPORTED_TYPE:
            return unsupported_type()
        if self is RotImageError.RESET_VECTOR_NOT_THUMB2:
            return reset_vector_not_thumb2()
        if self is RotImageError.RESET_VECTOR:
            return reset_vector()
        if self is RotImageError.SIGNATURE:
            return signature()
