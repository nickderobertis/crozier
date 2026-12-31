

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .restore_outcome_item import RestoreOutcomeItem


class RestoreOutcome(UniversalBaseModel):
    snapshot_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The snapshot driving Phase 1 of the restore. Null/absent for
    sweep-only restores (pure-create deployments with no captured
    manifest).
    """

    resources: typing.Optional[typing.List[RestoreOutcomeItem]] = None
    has_effective_changes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    `true` iff at least one entry in `resources` has an effective
    action (`action` is `restore` or `delete`). `false` when every
    resource would be skipped (all `skip` / `failed`). Consumers
    can gate the "Revert sync" confirm button on this — if false,
    executing the revert is a no-op.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
