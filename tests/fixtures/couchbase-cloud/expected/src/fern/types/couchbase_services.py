

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CouchbaseServices(enum.StrEnum):
    DATA = "data"
    INDEX = "index"
    QUERY = "query"
    SEARCH = "search"
    EVENTING = "eventing"
    ANALYTICS = "analytics"

    def visit(
        self,
        data: typing.Callable[[], T_Result],
        index: typing.Callable[[], T_Result],
        query: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
        eventing: typing.Callable[[], T_Result],
        analytics: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CouchbaseServices.DATA:
            return data()
        if self is CouchbaseServices.INDEX:
            return index()
        if self is CouchbaseServices.QUERY:
            return query()
        if self is CouchbaseServices.SEARCH:
            return search()
        if self is CouchbaseServices.EVENTING:
            return eventing()
        if self is CouchbaseServices.ANALYTICS:
            return analytics()
