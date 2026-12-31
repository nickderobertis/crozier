

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .blueprint_dependencies_sync_job_status import BlueprintDependenciesSyncJobStatus
from .blueprint_export_job_status import BlueprintExportJobStatus
from .blueprint_id import BlueprintId
from .blueprint_installation_job_options import BlueprintInstallationJobOptions
from .blueprint_installation_job_source_blueprint_type import BlueprintInstallationJobSourceBlueprintType
from .blueprint_installation_job_status import BlueprintInstallationJobStatus
from .blueprint_installation_job_sync_engine import BlueprintInstallationJobSyncEngine
from .blueprint_job_event import BlueprintJobEvent
from .blueprint_job_id import BlueprintJobId
from .blueprint_restore_job_status import BlueprintRestoreJobStatus
from .blueprint_restore_job_sync_engine import BlueprintRestoreJobSyncEngine
from .blueprint_validate_job_status import BlueprintValidateJobStatus
from .blueprint_verification_job_status import BlueprintVerificationJobStatus
from .blueprint_verification_job_sync_engine import BlueprintVerificationJobSyncEngine
from .caller_identity import CallerIdentity
from .formatted_error import FormattedError
from .resource_verification_result import ResourceVerificationResult
from .restore_outcome import RestoreOutcome
from .s3reference import S3Reference
from .v3resource_progress_entry import V3ResourceProgressEntry
from .verification_summary import VerificationSummary


class BlueprintJob_Export(UniversalBaseModel):
    job_type: typing.Literal["export"] = "export"
    blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BlueprintExportJobStatus] = None
    download_file: typing.Optional[S3Reference] = None
    id: typing.Optional[BlueprintJobId] = None
    events: typing.Optional[typing.List[BlueprintJobEvent]] = None
    triggered_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BlueprintJob_Install(UniversalBaseModel):
    job_type: typing.Literal["install"] = "install"
    source_blueprint_id: typing.Optional[BlueprintId] = None
    source_blueprint_type: typing.Optional[BlueprintInstallationJobSourceBlueprintType] = None
    source_org_id: typing.Optional[str] = None
    source_blueprint_file: typing.Optional[str] = None
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    destination_org_id: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    sync_engine: typing.Optional[BlueprintInstallationJobSyncEngine] = None
    resource_progress: typing.Optional[typing.List[V3ResourceProgressEntry]] = None
    options: typing.Optional[BlueprintInstallationJobOptions] = None
    status: typing.Optional[BlueprintInstallationJobStatus] = None
    id: typing.Optional[BlueprintJobId] = None
    events: typing.Optional[typing.List[BlueprintJobEvent]] = None
    triggered_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BlueprintJob_Restore(UniversalBaseModel):
    job_type: typing.Literal["restore"] = "restore"
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    destination_org_id: typing.Optional[str] = None
    install_job_id: typing.Optional[str] = None
    snapshot_id: typing.Optional[str] = None
    sync_engine: typing.Optional[BlueprintRestoreJobSyncEngine] = None
    status: typing.Optional[BlueprintRestoreJobStatus] = None
    restore_result: typing.Optional[RestoreOutcome] = None
    id: typing.Optional[BlueprintJobId] = None
    events: typing.Optional[typing.List[BlueprintJobEvent]] = None
    triggered_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BlueprintJob_DependenciesSync(UniversalBaseModel):
    job_type: typing.Literal["dependencies_sync"] = "dependencies_sync"
    blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BlueprintDependenciesSyncJobStatus] = None
    id: typing.Optional[BlueprintJobId] = None
    events: typing.Optional[typing.List[BlueprintJobEvent]] = None
    triggered_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BlueprintJob_Validate(UniversalBaseModel):
    job_type: typing.Literal["validate"] = "validate"
    blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BlueprintValidateJobStatus] = None
    valid: typing.Optional[bool] = None
    errors: typing.Optional[typing.List[FormattedError]] = None
    id: typing.Optional[BlueprintJobId] = None
    events: typing.Optional[typing.List[BlueprintJobEvent]] = None
    triggered_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BlueprintJob_Verification(UniversalBaseModel):
    job_type: typing.Literal["verification"] = "verification"
    source_org_id: typing.Optional[str] = None
    source_blueprint_id: typing.Optional[BlueprintId] = None
    destination_org_id: typing.Optional[str] = None
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    installation_job_id: typing.Optional[BlueprintJobId] = None
    sync_engine: typing.Optional[BlueprintVerificationJobSyncEngine] = None
    status: typing.Optional[BlueprintVerificationJobStatus] = None
    summary: typing.Optional[VerificationSummary] = None
    resource_results: typing.Optional[typing.List[ResourceVerificationResult]] = None
    resource_results_s3key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resource_results_s3_key"),
        pydantic.Field(alias="resource_results_s3_key"),
    ] = None
    id: typing.Optional[BlueprintJobId] = None
    events: typing.Optional[typing.List[BlueprintJobEvent]] = None
    triggered_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


BlueprintJob = typing_extensions.Annotated[
    typing.Union[
        BlueprintJob_Export,
        BlueprintJob_Install,
        BlueprintJob_Restore,
        BlueprintJob_DependenciesSync,
        BlueprintJob_Validate,
        BlueprintJob_Verification,
    ],
    pydantic.Field(discriminator="job_type"),
]
update_forward_refs(BlueprintJob_Export)
update_forward_refs(BlueprintJob_Install)
update_forward_refs(BlueprintJob_Restore)
update_forward_refs(BlueprintJob_DependenciesSync)
update_forward_refs(BlueprintJob_Validate)
update_forward_refs(BlueprintJob_Verification)
