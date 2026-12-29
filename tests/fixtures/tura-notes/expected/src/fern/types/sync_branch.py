

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sync_attachment import SyncAttachment
from .sync_revision import SyncRevision


class SyncBranch(UniversalBaseModel):
    revision: SyncRevision
    content_base64: typing.Optional[str] = pydantic.Field(default=None)
    """
    Canonical standard base64 of up to 8 MiB. Null exactly when revision.content is null.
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
