

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .infrastructure_migration_forbidden_error import InfrastructureMigrationForbiddenError


class InfrastructureMigrationForbidden(UniversalBaseModel):
    error: InfrastructureMigrationForbiddenError
    hint: str
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
