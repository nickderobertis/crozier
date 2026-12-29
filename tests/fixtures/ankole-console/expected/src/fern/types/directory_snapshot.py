

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DirectorySnapshot(UniversalBaseModel):
    approved_scope_fingerprint: typing.Optional[str] = None
    last_error: typing.Optional[str] = None
    last_started_at: typing.Optional[str] = None
    last_success_at: typing.Optional[str] = None
    member_uids: typing.List[str]
    missing_uids: typing.List[str]
    provider_id: str
    review_reason: typing.Optional[str] = None
    reviewed_at: typing.Optional[str] = None
    reviewed_by: typing.Optional[str] = None
    revision: int
    scope_fingerprint: typing.Optional[str] = None
    snapshot_fingerprint: typing.Optional[str] = None
    status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
