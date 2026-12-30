

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventType(enum.StrEnum):
    """
    ## CRUD events:
    * `CREATE`
    * `READ`
    * `UPDATE`
    * `DELETE`
    ## System events:
    * `ACCESS` - login, logout, authorization, throttling
    * `EXECUTE` - send, queue, schedule, transfer, move
    * `CANCEL` - terminate, abort, decommission, kill
    * `DROP` - skip, omit, ignore, disregard
    """

    CREATE = "CREATE"
    READ = "READ"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    ACCESS = "ACCESS"
    EXECUTE = "EXECUTE"
    CANCEL = "CANCEL"
    DROP = "DROP"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        read: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        access: typing.Callable[[], T_Result],
        execute: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
        drop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventType.CREATE:
            return create()
        if self is EventType.READ:
            return read()
        if self is EventType.UPDATE:
            return update()
        if self is EventType.DELETE:
            return delete()
        if self is EventType.ACCESS:
            return access()
        if self is EventType.EXECUTE:
            return execute()
        if self is EventType.CANCEL:
            return cancel()
        if self is EventType.DROP:
            return drop()
