

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .database_status_dto import DatabaseStatusDto
from .memory_usage_dto import MemoryUsageDto
from .status_credential_dto import StatusCredentialDto
from .status_issuance_dto import StatusIssuanceDto


class StatusDto(UniversalBaseModel):
    database: DatabaseStatusDto
    uptime: float
    memory_usage: typing_extensions.Annotated[
        MemoryUsageDto, FieldMetadata(alias="memoryUsage"), pydantic.Field(alias="memoryUsage")
    ]
    issuance: StatusIssuanceDto
    credentials: StatusCredentialDto
    keys: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
