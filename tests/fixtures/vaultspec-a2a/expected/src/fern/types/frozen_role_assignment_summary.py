

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frozen_execution_snapshot_summary import FrozenExecutionSnapshotSummary
from .frozen_native_control_summary import FrozenNativeControlSummary
from .frozen_selection_provenance_summary import FrozenSelectionProvenanceSummary


class FrozenRoleAssignmentSummary(UniversalBaseModel):
    """
    One role's exact primary and ordered fallback execution snapshots.
    """

    provider_id: str
    provider_display_name: typing.Optional[str] = None
    execution_mode: str
    catalog_revision: str
    entry_id: str
    model_name: str
    model_display_name: typing.Optional[str] = None
    controls: typing.Optional[typing.List[FrozenNativeControlSummary]] = None
    role_id: str
    agent_id: typing.Optional[str] = None
    fallbacks: typing.Optional[typing.List[FrozenExecutionSnapshotSummary]] = None
    provenance: FrozenSelectionProvenanceSummary

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
