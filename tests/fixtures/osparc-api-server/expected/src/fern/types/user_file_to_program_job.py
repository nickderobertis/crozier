

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_id import JobId


class UserFileToProgramJob(UniversalBaseModel):
    filename: str = pydantic.Field()
    """
    File name
    """

    filesize: int = pydantic.Field()
    """
    File size in bytes
    """

    sha256checksum: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="sha256_checksum"),
        pydantic.Field(alias="sha256_checksum", description="SHA256 checksum"),
    ]
    """
    SHA256 checksum
    """

    program_key: str = pydantic.Field()
    """
    Program identifier
    """

    program_version: str = pydantic.Field()
    """
    Program version
    """

    job_id: JobId = pydantic.Field()
    """
    Job identifier
    """

    workspace_path: str = pydantic.Field()
    """
    The file's relative path within the job's workspace directory. E.g. 'workspace/myfile.txt'
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
