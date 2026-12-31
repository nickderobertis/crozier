

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorResponseErrorType(enum.StrEnum):
    INTERNAL = "INTERNAL"
    AUTHENTICATION = "AUTHENTICATION"
    AUTHORIZATION = "AUTHORIZATION"
    VALIDATION = "VALIDATION"
    NOT_FOUND = "NOT_FOUND"
    UNPROCESSABLE_ENTITY = "UNPROCESSABLE_ENTITY"
    FORBIDDEN = "FORBIDDEN"

    def visit(
        self,
        internal: typing.Callable[[], T_Result],
        authentication: typing.Callable[[], T_Result],
        authorization: typing.Callable[[], T_Result],
        validation: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        unprocessable_entity: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorResponseErrorType.INTERNAL:
            return internal()
        if self is ErrorResponseErrorType.AUTHENTICATION:
            return authentication()
        if self is ErrorResponseErrorType.AUTHORIZATION:
            return authorization()
        if self is ErrorResponseErrorType.VALIDATION:
            return validation()
        if self is ErrorResponseErrorType.NOT_FOUND:
            return not_found()
        if self is ErrorResponseErrorType.UNPROCESSABLE_ENTITY:
            return unprocessable_entity()
        if self is ErrorResponseErrorType.FORBIDDEN:
            return forbidden()
