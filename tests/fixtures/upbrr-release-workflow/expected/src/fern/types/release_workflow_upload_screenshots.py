

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_resource_id import PublicResourceId


class ReleaseWorkflowUploadScreenshots(UniversalBaseModel):
    artifact_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[PublicResourceId]],
        FieldMetadata(alias="artifactIds"),
        pydantic.Field(alias="artifactIds"),
    ] = None
    comparison_paths: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="comparisonPaths"),
        pydantic.Field(alias="comparisonPaths"),
    ] = None
    comparison_primary_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="comparisonPrimaryIndex"),
        pydantic.Field(alias="comparisonPrimaryIndex"),
    ] = None
    count: typing.Optional[int] = None
    frames: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
