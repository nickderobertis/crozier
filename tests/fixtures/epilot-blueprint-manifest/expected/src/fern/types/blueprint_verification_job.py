

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .blueprint_id import BlueprintId
from .blueprint_job_id import BlueprintJobId
from .blueprint_verification_job_status import BlueprintVerificationJobStatus
from .blueprint_verification_job_sync_engine import BlueprintVerificationJobSyncEngine
from .common_blueprint_job_fields import CommonBlueprintJobFields
from .resource_verification_result import ResourceVerificationResult
from .verification_summary import VerificationSummary


class BlueprintVerificationJob(CommonBlueprintJobFields):
    source_org_id: typing.Optional[str] = None
    source_blueprint_id: typing.Optional[BlueprintId] = None
    destination_org_id: typing.Optional[str] = None
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    installation_job_id: typing.Optional[BlueprintJobId] = pydantic.Field(default=None)
    """
    Install job this verification is checking, when known.
    """

    sync_engine: typing.Optional[BlueprintVerificationJobSyncEngine] = pydantic.Field(default=None)
    """
    Install engine used by the linked installation job, when known.
    """

    status: typing.Optional[BlueprintVerificationJobStatus] = None
    summary: typing.Optional[VerificationSummary] = None
    resource_results: typing.Optional[typing.List[ResourceVerificationResult]] = None
    resource_results_s3key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resource_results_s3_key"),
        pydantic.Field(
            alias="resource_results_s3_key",
            description="S3 key for detailed results when too large for inline storage.",
        ),
    ] = None
    """
    S3 key for detailed results when too large for inline storage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
