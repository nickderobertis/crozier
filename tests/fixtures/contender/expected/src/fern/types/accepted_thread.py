

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .anchor_kind import AnchorKind
from .severity import Severity


class AcceptedThread(UniversalBaseModel):
    """
    An accepted review thread the owner echoes back to `/apply`. Reviews are now persisted (ADR
    0013), but `/apply` still takes the client's accepted-thread echo — the server re-grounds them
    against stored truth (invariant 2), so resolving accepted threads from the stored review row is
    optional hardening, out of scope. The surface emits `Thread` SUBCLASSES with extra fields
    (`SlopThread.flag`, `FactCheckThread.claim`/`verdict`/`sourceId`) plus the frontend's
    `key`/`source`; `CamelModel` is `extra="forbid"`, so a verbatim echo would 422 at the boundary.
    This **ignores** the report-only / UI-only extras, keeping just the anchor + `suggestedRevision`
    the Corrector needs — and stays a `Thread`, so `ground_thread_anchors` accepts it.
    """

    anchor_id: typing_extensions.Annotated[str, FieldMetadata(alias="anchorId"), pydantic.Field(alias="anchorId")]
    anchor_kind: typing_extensions.Annotated[
        typing.Optional[AnchorKind], FieldMetadata(alias="anchorKind"), pydantic.Field(alias="anchorKind")
    ] = None
    comment: str
    severity: Severity
    suggested_revision: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="suggestedRevision"), pydantic.Field(alias="suggestedRevision")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
