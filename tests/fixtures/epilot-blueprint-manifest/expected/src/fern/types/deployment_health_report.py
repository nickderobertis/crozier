

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId
from .blueprint_job_id import BlueprintJobId
from .deployment_health_report_status import DeploymentHealthReportStatus
from .deployment_health_report_summary import DeploymentHealthReportSummary
from .health_finding import HealthFinding
from .health_scan_coverage import HealthScanCoverage


class DeploymentHealthReport(UniversalBaseModel):
    status: DeploymentHealthReportStatus
    job_id: BlueprintJobId
    blueprint_instance_id: BlueprintId
    destination_org_id: str
    generated_at: dt.datetime
    html_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Presigned link to the rendered HTML report (present once the check completed)
    """

    summary: typing.Optional[DeploymentHealthReportSummary] = None
    findings: typing.Optional[typing.List[HealthFinding]] = None
    coverage: typing.Optional[HealthScanCoverage] = None
    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Failure reason when status is `failed`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
