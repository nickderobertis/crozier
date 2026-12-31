

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .app import App


class BackupBundle(UniversalBaseModel):
    """
    Versioned export of every app, label, snapshot, annotation,
    notification, focus state, and feature-flag override. Restorable into
    any release that understands this bundle format or a later one.

    Exported envelopes also carry a `signature` object (HMAC-SHA256 over
    the canonicalised envelope, keyed per install). Restoring a bundle
    whose signature doesn't match the target install requires
    `allowUntrusted` — see `POST /api/backup/restore`.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    Bundle format version — not the app version.
    """

    exported_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="exportedAt"), pydantic.Field(alias="exportedAt")
    ] = None
    apps: typing.Optional[typing.List[App]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
