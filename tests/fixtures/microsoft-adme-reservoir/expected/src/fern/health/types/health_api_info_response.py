

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class HealthApiInfoResponse(UniversalBaseModel):
    artifact_id: typing_extensions.Annotated[str, FieldMetadata(alias="artifactId"), pydantic.Field(alias="artifactId")]
    build_time: typing_extensions.Annotated[str, FieldMetadata(alias="buildTime"), pydantic.Field(alias="buildTime")]
    commit_id: typing_extensions.Annotated[str, FieldMetadata(alias="commitId"), pydantic.Field(alias="commitId")]
    commit_time: typing_extensions.Annotated[str, FieldMetadata(alias="commitTime"), pydantic.Field(alias="commitTime")]
    group_id: typing_extensions.Annotated[str, FieldMetadata(alias="groupId"), pydantic.Field(alias="groupId")]
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
