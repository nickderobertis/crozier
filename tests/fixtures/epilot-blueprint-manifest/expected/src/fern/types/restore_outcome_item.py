

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .restore_outcome_item_action import RestoreOutcomeItemAction
from .restore_outcome_item_co_owned_by_item import RestoreOutcomeItemCoOwnedByItem
from .restore_outcome_item_protected_by_item import RestoreOutcomeItemProtectedByItem
from .restore_outcome_item_reason import RestoreOutcomeItemReason


class RestoreOutcomeItem(UniversalBaseModel):
    lineage_id: str
    type: str
    name: typing.Optional[str] = None
    target_id: typing.Optional[str] = None
    action: RestoreOutcomeItemAction = pydantic.Field()
    """
    On `restore-preview`: the action the restore would take.
    On `restore_result`: the action that was applied.
    `failed` only appears on `restore_result`.
    """

    reason: typing.Optional[RestoreOutcomeItemReason] = pydantic.Field(default=None)
    """
    Only set when `action == skip`.
    """

    last_synced_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Only set when `reason == modified`. From the lineage row's last install write.
    """

    current_updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Only set when `reason == modified`. From the destination resource's current state.
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Only set when `action == failed`.
    """

    is_hidden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Mirrors the install manifest's `is_hidden` for this resource —
    helper resources (entity mappings, datasources, flow-template
    automations) the UI hides on every other resources view. Absent
    on rows from legacy installs without a persisted manifest.
    """

    co_owned_by: typing.Optional[typing.List[RestoreOutcomeItemCoOwnedByItem]] = pydantic.Field(default=None)
    """
    Only set when `reason == co_owned`. The other live blueprint
    instances that still own this resource's lineage row — the
    "another sync" the skip refers to.
    """

    protected_by: typing.Optional[typing.List[RestoreOutcomeItemProtectedByItem]] = pydantic.Field(default=None)
    """
    Only set when `reason == dependency_protected`. The surviving
    resource(s) whose 'hard' reference to this one is why it wasn't
    deleted (e.g. a skipped Journey still triggering this Automation).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
