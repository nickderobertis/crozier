

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationMountKind(enum.StrEnum):
    """
    New authoring uses object_store. The historical s3 value is a compatibility input normalized before a new revision is signed.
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
        if self is PublicationMountKind.POSTGRES:
            return postgres()
        if self is PublicationMountKind.SQLITE:
            return sqlite()
        if self is PublicationMountKind.OBJECT_STORE:
            return object_store()
        if self is PublicationMountKind.REDIS:
            return redis()
        if self is PublicationMountKind.S3:
            return s3()
