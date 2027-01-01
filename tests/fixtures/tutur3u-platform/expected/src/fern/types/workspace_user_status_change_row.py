

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkspaceUserStatusChangeRow(UniversalBaseModel):
    actor_auth_uid: typing.Optional[str] = None
    archived: bool
    archived_until: typing.Optional[str] = None
    audit_record_version_id: typing.Optional[int] = None
    created_at: str
    creator_id: typing.Optional[str] = None
    id: str
    source: str
    user_id: str
    ws_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
