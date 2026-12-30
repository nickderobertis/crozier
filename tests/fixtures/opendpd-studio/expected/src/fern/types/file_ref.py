

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FileRef(UniversalBaseModel):
    """
    A file inside a known container (workspace, run or dataset directory).
    Paths are relative POSIX paths; absolute paths and ``..`` are rejected so
    a manifest can never point outside its container.
    """

    path: str
    sha256: typing.Optional[str] = None
    size_bytes: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
