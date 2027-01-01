

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .git_file_status_status import GitFileStatusStatus


class GitFileStatus(UniversalBaseModel):
    path: str
    status: GitFileStatusStatus
    staged: bool
    added: float
    removed: float
    old_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="oldPath"), pydantic.Field(alias="oldPath")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
