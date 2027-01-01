

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, update_forward_refs
from .blueprint_install_status import BlueprintInstallStatus
from .caller_identity import CallerIdentity
from .common_import_fields_imported_resources import CommonImportFieldsImportedResources
from .common_manifest_fields_deployed_from import CommonManifestFieldsDeployedFrom
from .common_manifest_fields_deployed_to_item import CommonManifestFieldsDeployedToItem
from .common_markdown_fields import CommonMarkdownFields
from .job import Job
from .job_id import JobId
from .manifest_id import ManifestId
from .manifest_source import ManifestSource
from .manifest_timestamp_fields import ManifestTimestampFields
from .pre_install_requirements import PreInstallRequirements
from .s3reference import S3Reference


class Manifest(CommonMarkdownFields, ManifestTimestampFields):
    import_job_id: typing.Optional[JobId] = None
    previous_jobs_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of job IDs that were used to install the manifest
    """

    previous_jobs: typing.Optional[typing.List[Job]] = pydantic.Field(default=None)
    """
    List of jobs that were used to install the manifest
    """

    manifest_id: typing.Optional[ManifestId] = None
    source_type: typing.Optional[ManifestSource] = None
    source_blueprint_name: typing.Optional[str] = None
    source_blueprint_slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL slug of a blueprint from the epilot marketplace
    """

    source_blueprint_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Version of the blueprint (semver)
    """

    pre_install_requirements: typing.Optional[PreInstallRequirements] = None
    source_blueprint_file: typing.Optional[str] = pydantic.Field(default=None)
    """
    A URL to download the source blueprint file used to import the blueprint
    """

    docs_link: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to the blueprint documentation
    """

    source_blueprint_file_ref: typing.Optional[S3Reference] = None
    install_status: typing.Optional[BlueprintInstallStatus] = None
    install_status_description: typing.Optional[str] = None
    is_verified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the manifest comes from a trusted source and is signed by epilot
    """

    created_by: typing.Optional[CallerIdentity] = None
    updated_by: typing.Optional[CallerIdentity] = None
    manifest_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Version of the manifest (semver)
    """

    selected_resources_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    All the resources that were selected to be exported, used to pre-select the resources when updating a sandbox manifest
    """

    ready_imported_resources_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    All the resources that were marked as ready by the user
    """

    deployed_from: typing.Optional[CommonManifestFieldsDeployedFrom] = pydantic.Field(default=None)
    """
    Information about the manifest that was deployed from, used to update existing deployments instead of always creating new ones
    """

    deployed_to: typing.Optional[typing.List[CommonManifestFieldsDeployedToItem]] = pydantic.Field(default=None)
    """
    Information about the manifest that was deployed to, used to update existing deployments instead of always creating new ones
    """

    imported_resources: typing.Optional[CommonImportFieldsImportedResources] = pydantic.Field(default=None)
    """
    An array of tree-like JSON objects or a singular tree-like JSON object representing the resources to import
    """

    large_imported_resources_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    An URL to download the imported resources when the resources are too large to be included in the response
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Manifest)
