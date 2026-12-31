

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExecutionMountKind(enum.StrEnum):
    """
    Runtime records may contain legacy s3. Capability grants remain exact to the record's kind and are not interchangeable aliases.
    """

    POSTGRES = "postgres"
    SQLITE = "sqlite"
    OBJECT_STORE = "object_store"
    REDIS = "redis"
    S3 = "s3"

    def visit(
        self,
        postgres: typing.Callable[[], T_Result],
        sqlite: typing.Callable[[], T_Result],
        object_store: typing.Callable[[], T_Result],
        redis: typing.Callable[[], T_Result],
        s3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExecutionMountKind.POSTGRES:
            return postgres()
        if self is ExecutionMountKind.SQLITE:
            return sqlite()
        if self is ExecutionMountKind.OBJECT_STORE:
            return object_store()
        if self is ExecutionMountKind.REDIS:
            return redis()
        if self is ExecutionMountKind.S3:
            return s3()
