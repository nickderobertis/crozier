

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sync_attachment import SyncAttachment
from .sync_branch import SyncBranch
from .sync_revision import SyncRevision


class SyncPublication(UniversalBaseModel):
    workspace: str = pydantic.Field()
    """
    Inbox UUID returned by the metadata page.
    """

    expected: typing.Optional[str] = pydantic.Field(default=None)
    """
    Observed current head, or null for a new note. Mismatch is 409.
    """

    revision: SyncRevision
    content_base64: typing.Optional[str] = pydantic.Field(default=None)
    """
    Canonical standard base64 of up to 8 MiB. Null exactly when revision.content is null.
    """

    branches: typing.Optional[typing.List[SyncBranch]] = pydantic.Field(default=None)
    """
    Optional divergent history in parent-before-child order. Only accepted atomically with a two-parent resolution consuming the observed expected head. Total decoded bytes including result are limited to 8 MiB. Omitted for linear publications.
    """

    history: typing.Optional[typing.List[SyncRevision]] = pydantic.Field(default=None)
    """
    Metadata retained when an offline operator prune removes acknowledged divergent branch payloads. Clients preserve it to validate ancestry. Publishers cannot introduce this field. The combined branches and history count is limited to 20.
    """

    attachments: typing.Optional[typing.List[SyncAttachment]] = pydantic.Field(default=None)
    """
    Optional referenced local binary files. Paths are workspace-relative, scoped and unique. Combined note, attachment and branch bytes must fit 8 MiB. Tombstones cannot contain attachments. Publishing requires create and update permission.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
