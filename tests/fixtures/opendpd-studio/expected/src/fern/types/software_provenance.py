

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SoftwareProvenance(UniversalBaseModel):
    git_commit: typing.Optional[str] = None
    git_dirty: typing.Optional[bool] = None
    opendpd_version: str
    platform: str
    python_version: str
    torch_version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
