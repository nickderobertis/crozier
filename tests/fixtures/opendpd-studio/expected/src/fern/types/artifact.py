

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .artifact_kind import ArtifactKind
from .file_ref import FileRef


class Artifact(UniversalBaseModel):
    artifact_id: str
    created_at: typing.Optional[dt.datetime] = None
    description: typing.Optional[str] = None
    file: FileRef
    kind: ArtifactKind
    required: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
