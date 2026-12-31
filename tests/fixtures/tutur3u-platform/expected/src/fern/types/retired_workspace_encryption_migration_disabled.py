

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .retired_workspace_encryption_migration_disabled_error import RetiredWorkspaceEncryptionMigrationDisabledError


class RetiredWorkspaceEncryptionMigrationDisabled(UniversalBaseModel):
    error: RetiredWorkspaceEncryptionMigrationDisabledError
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
