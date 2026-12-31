

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostApiBackupPreviewResponse(UniversalBaseModel):
    app_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="appCount"), pydantic.Field(alias="appCount")
    ] = None
    snapshot_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="snapshotCount"), pydantic.Field(alias="snapshotCount")
    ] = None
    annotation_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="annotationCount"), pydantic.Field(alias="annotationCount")
    ] = None
    bundle_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bundleVersion"), pydantic.Field(alias="bundleVersion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
