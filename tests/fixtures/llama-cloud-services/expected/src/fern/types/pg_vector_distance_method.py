

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PgVectorDistanceMethod(enum.StrEnum):
    """
    Distance methods for PGVector.
    Docs:
    https://github.com/pgvector/pgvector?tab=readme-ov-file#query-options
    """

    L2 = "l2"
    IP = "ip"
    COSINE = "cosine"
    L1 = "l1"
    HAMMING = "hamming"
    JACCARD = "jaccard"

    def visit(
        self,
        l2: typing.Callable[[], T_Result],
        ip: typing.Callable[[], T_Result],
        cosine: typing.Callable[[], T_Result],
        l1: typing.Callable[[], T_Result],
        hamming: typing.Callable[[], T_Result],
        jaccard: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PgVectorDistanceMethod.L2:
            return l2()
        if self is PgVectorDistanceMethod.IP:
            return ip()
        if self is PgVectorDistanceMethod.COSINE:
            return cosine()
        if self is PgVectorDistanceMethod.L1:
            return l1()
        if self is PgVectorDistanceMethod.HAMMING:
            return hamming()
        if self is PgVectorDistanceMethod.JACCARD:
            return jaccard()
