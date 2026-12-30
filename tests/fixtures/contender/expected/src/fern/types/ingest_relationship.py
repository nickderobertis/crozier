

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IngestRelationship(enum.StrEnum):
    """
    How a proposal relates to the CURRENT master — **server-derived after re-grounding, never a
    model output**. `net_new` adds a unit the master lacks; `enrich` appends a new highlight to an
    existing work entry (`targetWorkId`); `correction` overwrites an already-set basics field
    (`currentValue` shows what it replaces). Only `net_new` is bulk-acceptable — enrich/correction
    need a deliberate per-item accept (invariant 2).
    """

    NET_NEW = "net-new"
    ENRICH = "enrich"
    CORRECTION = "correction"

    def visit(
        self,
        net_new: typing.Callable[[], T_Result],
        enrich: typing.Callable[[], T_Result],
        correction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IngestRelationship.NET_NEW:
            return net_new()
        if self is IngestRelationship.ENRICH:
            return enrich()
        if self is IngestRelationship.CORRECTION:
            return correction()
