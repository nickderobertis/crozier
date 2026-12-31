

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .retired_workspace_export_migration_disabled_error import RetiredWorkspaceExportMigrationDisabledError


class RetiredWorkspaceExportMigrationDisabled(UniversalBaseModel):
    error: RetiredWorkspaceExportMigrationDisabledError
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
