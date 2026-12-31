

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId
from .blueprint_job_id import BlueprintJobId
from .latest_blueprint_verification_status import LatestBlueprintVerificationStatus
from .latest_blueprint_verification_sync_engine import LatestBlueprintVerificationSyncEngine
from .verification_summary import VerificationSummary


class LatestBlueprintVerification(UniversalBaseModel):
    job_id: typing.Optional[BlueprintJobId] = None
    status: typing.Optional[LatestBlueprintVerificationStatus] = None
    triggered_at: typing.Optional[dt.datetime] = None
    source_org_id: typing.Optional[str] = None
    source_blueprint_id: typing.Optional[BlueprintId] = None
    destination_org_id: typing.Optional[str] = None
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    installation_job_id: typing.Optional[BlueprintJobId] = None
    sync_engine: typing.Optional[LatestBlueprintVerificationSyncEngine] = None
    summary: typing.Optional[VerificationSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
