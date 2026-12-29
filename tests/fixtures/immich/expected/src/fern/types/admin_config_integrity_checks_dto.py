

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_config_integrity_checksum_job_dto import AdminConfigIntegrityChecksumJobDto
from .admin_config_integrity_job_dto import AdminConfigIntegrityJobDto


class AdminConfigIntegrityChecksDto(UniversalBaseModel):
    """
    Integrity checks config
    """

    checksum_files: typing_extensions.Annotated[
        AdminConfigIntegrityChecksumJobDto, FieldMetadata(alias="checksumFiles"), pydantic.Field(alias="checksumFiles")
    ]
    missing_files: typing_extensions.Annotated[
        AdminConfigIntegrityJobDto, FieldMetadata(alias="missingFiles"), pydantic.Field(alias="missingFiles")
    ]
    untracked_files: typing_extensions.Annotated[
        AdminConfigIntegrityJobDto, FieldMetadata(alias="untrackedFiles"), pydantic.Field(alias="untrackedFiles")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
