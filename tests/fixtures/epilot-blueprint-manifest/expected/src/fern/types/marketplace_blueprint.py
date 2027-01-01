

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId
from .blueprint_job_id import BlueprintJobId
from .blueprint_note import BlueprintNote
from .blueprint_resource import BlueprintResource
from .caller_identity import CallerIdentity
from .common_blueprint_fields_deployments_item import CommonBlueprintFieldsDeploymentsItem
from .common_blueprint_fields_description import CommonBlueprintFieldsDescription
from .common_blueprint_fields_installation_status import CommonBlueprintFieldsInstallationStatus
from .common_blueprint_fields_required_features import CommonBlueprintFieldsRequiredFeatures
from .latest_blueprint_verification import LatestBlueprintVerification
from .marketplace_blueprint_source_type import MarketplaceBlueprintSourceType


class MarketplaceBlueprint(UniversalBaseModel):
    docs_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to the blueprint documentation
    """

    source_type: MarketplaceBlueprintSourceType
    resources: typing.Optional[typing.List[BlueprintResource]] = None
    recommended_apps: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of recommended app IDs for the blueprint
    """

    has_update_available: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether a newer version is available in the marketplace.
    """

    latest_marketplace_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The latest version available in the marketplace.
    """

    installation_link: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to install/update the blueprint from the marketplace.
    """

    id: typing.Optional[BlueprintId] = None
    title: str
    slug: typing.Optional[str] = None
    description: typing.Optional[CommonBlueprintFieldsDescription] = None
    notes: typing.Optional[typing.List[BlueprintNote]] = pydantic.Field(default=None)
    """
    Internal collaboration notes, oldest first. Each entry is stamped with
    its author and creation time server-side; an edit rewrites only `text`
    and stamps `updated_at`, so the history of who noted what stays intact.
    Written via `addBlueprintNote` / `updateBlueprintNote` /
    `deleteBlueprintNote`, not by `updateBlueprint`.
    
    Available on every blueprint including marketplace ones (whose
    `description` is read-only), and never included in the published
    marketplace package — see `buildMetadata` in
    `services/blueprint-v3/published-blueprint.ts`. Carried to a
    destination org only when an install/sync passes
    `options.sync_notes: true`.
    """

    version: typing.Optional[str] = None
    deployments: typing.Optional[typing.List[CommonBlueprintFieldsDeploymentsItem]] = None
    is_verified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the blueprint is verified by epilot
    """

    latest_verification: typing.Optional[LatestBlueprintVerification] = None
    ignored_resource_addresses: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Resource addresses excluded during the latest install/update and ignored by verification.
    """

    installation_status: typing.Optional[CommonBlueprintFieldsInstallationStatus] = None
    active_restore_job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the restore (revert) job currently holding a lock on this
    blueprint instance's resources, or null/absent when no revert is
    running. Deliberately separate from `installation_status`: installs
    and reverts stay decoupled, so a revert must not overwrite install
    health — `installation_status` keeps reflecting the actual install
    outcome (and drives the install badge in the Blueprints overview)
    for the duration of the revert.
    """

    active_restore_started_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO timestamp of when the current restore lock
    (`active_restore_job_id`) was acquired, or null/absent when no revert
    is running. Written and cleared alongside `active_restore_job_id`.
    Lets the lock self-expire: a lock older than the staleness threshold
    (whose job never completed the sweep, e.g. the state machine was
    aborted) is treated as stale so a new revert can proceed instead of
    being blocked forever.
    """

    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None
    updated_by: typing.Optional[CallerIdentity] = None
    installation_job_ids: typing.Optional[typing.List[BlueprintJobId]] = None
    source_blueprint_id: typing.Optional[BlueprintId] = pydantic.Field(default=None)
    """
    ID of the blueprint that brought this blueprint to the destination org (deployed or installed)
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the blueprint is archived (soft-deleted). Archived blueprints are hidden from the main list.
    """

    required_features: typing.Optional[CommonBlueprintFieldsRequiredFeatures] = pydantic.Field(default=None)
    """
    Feature constraints for blueprint installation
    """

    zip_file_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom name for the exported zip file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
