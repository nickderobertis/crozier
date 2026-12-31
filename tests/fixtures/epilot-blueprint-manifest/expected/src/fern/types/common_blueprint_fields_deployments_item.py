

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .caller_identity import CallerIdentity
from .common_blueprint_fields_deployments_item_restore_details import CommonBlueprintFieldsDeploymentsItemRestoreDetails
from .common_blueprint_fields_deployments_item_restore_status import CommonBlueprintFieldsDeploymentsItemRestoreStatus
from .common_blueprint_fields_deployments_item_status import CommonBlueprintFieldsDeploymentsItemStatus


class CommonBlueprintFieldsDeploymentsItem(UniversalBaseModel):
    source_org_id: typing.Optional[str] = None
    source_blueprint_id: typing.Optional[str] = None
    destination_org_id: typing.Optional[str] = None
    destination_blueprint_id: typing.Optional[str] = None
    job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Blueprint installation job that created or updated this deployment record
    """

    triggered_at: typing.Optional[dt.datetime] = None
    performed_by: typing.Optional[CallerIdentity] = pydantic.Field(default=None)
    """
    Who actually ran this synchronization — the caller of the install job.
    Absent on deployments recorded before this field existed; consumers
    should fall back to the blueprint's `updated_by` for those.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    User-provided note about this synchronization
    """

    status: typing.Optional[CommonBlueprintFieldsDeploymentsItemStatus] = pydantic.Field(default=None)
    """
    Outcome of this deployment
    """

    restore_details: typing.Optional[CommonBlueprintFieldsDeploymentsItemRestoreDetails] = pydantic.Field(default=None)
    """
    Restore lifecycle metadata for this deployment.
    """

    has_revertible_changes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Deprecated. Use `restore_details.has_revertible_changes`.
    """

    last_restore_job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Deprecated. Use `restore_details.last_restore_job_id`.
    """

    restore_status: typing.Optional[CommonBlueprintFieldsDeploymentsItemRestoreStatus] = pydantic.Field(default=None)
    """
    Deprecated. Use `restore_details.status`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
