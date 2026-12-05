

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorErrno(enum.StrEnum):
    """
    The symbolic errno.
    """

    EINVAL = "EINVAL"
    EACCES = "EACCES"
    ENOENT = "ENOENT"
    EBUSY = "EBUSY"
    EOPNOTSUPP = "EOPNOTSUPP"
    ETIMEDOUT = "ETIMEDOUT"
    EIO = "EIO"

    def visit(
        self,
        einval: typing.Callable[[], T_Result],
        eacces: typing.Callable[[], T_Result],
        enoent: typing.Callable[[], T_Result],
        ebusy: typing.Callable[[], T_Result],
        eopnotsupp: typing.Callable[[], T_Result],
        etimedout: typing.Callable[[], T_Result],
        eio: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorErrno.EINVAL:
            return einval()
        if self is ErrorErrno.EACCES:
            return eacces()
        if self is ErrorErrno.ENOENT:
            return enoent()
        if self is ErrorErrno.EBUSY:
            return ebusy()
        if self is ErrorErrno.EOPNOTSUPP:
            return eopnotsupp()
        if self is ErrorErrno.ETIMEDOUT:
            return etimedout()
        if self is ErrorErrno.EIO:
            return eio()
