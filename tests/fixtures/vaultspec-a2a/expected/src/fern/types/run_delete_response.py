

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cleanup_kind import CleanupKind
from .run_delete_response_api_version import RunDeleteResponseApiVersion


class RunDeleteResponse(UniversalBaseModel):
    """
    Report a deletion that finalized over state no pass could remove.

    Carried only on that one outcome. A clean deletion answers with no body at
    all, so the presence of this body IS the signal that external state was
    stranded. Names the KINDS of item left behind and nothing more: a concrete
    checkpoint id or artifact path is control-plane state and never the
    caller's to receive.
    """

    api_version: typing.Optional[RunDeleteResponseApiVersion] = None
    run_id: str
    deleted: typing.Optional[bool] = None
    cleanup_abandoned: typing.Optional[bool] = None
    abandoned_kinds: typing.List[CleanupKind]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
