

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3CouchbaseServices(enum.StrEnum):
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
        if self is V3CouchbaseServices.DATA:
            return data()
        if self is V3CouchbaseServices.INDEX:
            return index()
        if self is V3CouchbaseServices.QUERY:
            return query()
        if self is V3CouchbaseServices.SEARCH:
            return search()
        if self is V3CouchbaseServices.EVENTING:
            return eventing()
        if self is V3CouchbaseServices.ANALYTICS:
            return analytics()
