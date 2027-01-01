

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.resource_replacement import ResourceReplacement
from .create_plan_request_s3ref_deployed_from import CreatePlanRequestS3RefDeployedFrom
from .create_plan_request_s3ref_s3ref import CreatePlanRequestS3RefS3Ref
from .create_plan_request_s3ref_source import CreatePlanRequestS3RefSource


class CreatePlanRequestS3Ref(UniversalBaseModel):
    s3ref: CreatePlanRequestS3RefS3Ref = pydantic.Field()
    """
    s3ref of manifest file uploaded via `uploadManifest`
    """

    manifest_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Update an existing manifest (optional)
    """

    job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Continue a previous job
    """

    source: typing.Optional[CreatePlanRequestS3RefSource] = pydantic.Field(default=None)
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
        typing.Optional[CreatePlanRequestS3RefDeployedFrom],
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
