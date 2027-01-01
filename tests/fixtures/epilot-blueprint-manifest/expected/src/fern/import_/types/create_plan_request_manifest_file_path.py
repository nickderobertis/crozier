

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.resource_replacement import ResourceReplacement
from .create_plan_request_manifest_file_path_deployed_from import CreatePlanRequestManifestFilePathDeployedFrom
from .create_plan_request_manifest_file_path_source import CreatePlanRequestManifestFilePathSource


class CreatePlanRequestManifestFilePath(UniversalBaseModel):
    manifest_file_path: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="manifestFilePath"),
        pydantic.Field(alias="manifestFilePath", description="Manifest s3 key uploaded via `uploadManifest`"),
    ]
    """
    Manifest s3 key uploaded via `uploadManifest`
    """

    manifest_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Update an existing manifest (optional)
    """

    job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Continue a previous job
    """

    source: typing.Optional[CreatePlanRequestManifestFilePathSource] = pydantic.Field(default=None)
    """
    Source of the manifest
    """

    resources_to_ignore: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="resourcesToIgnore"),
        pydantic.Field(alias="resourcesToIgnore", description="List of resources to ignore changes for"),
    ] = None
    """
    List of resources to ignore changes for
    """

    resource_replacements: typing_extensions.Annotated[
        typing.Optional[typing.List[ResourceReplacement]],
        FieldMetadata(alias="resourceReplacements"),
        pydantic.Field(
            alias="resourceReplacements", description="List of resource replacements to apply during import"
        ),
    ] = None
    """
    List of resource replacements to apply during import
    """

    deployed_from: typing_extensions.Annotated[
        typing.Optional[CreatePlanRequestManifestFilePathDeployedFrom],
        FieldMetadata(alias="deployedFrom"),
        pydantic.Field(alias="deployedFrom"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
