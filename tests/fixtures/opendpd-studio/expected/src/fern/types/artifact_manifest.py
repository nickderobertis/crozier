

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .artifact import Artifact


class ArtifactManifest(UniversalBaseModel):
    artifacts: typing.Optional[typing.List[Artifact]] = None
    complete: typing.Optional[bool] = None
    run_id: str
    schema_version: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
