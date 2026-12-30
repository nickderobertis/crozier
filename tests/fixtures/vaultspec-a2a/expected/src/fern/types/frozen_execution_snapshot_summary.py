

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frozen_native_control_summary import FrozenNativeControlSummary


class FrozenExecutionSnapshotSummary(UniversalBaseModel):
    """
    Catalog provenance and exact provider inputs for one execution lane.
    """

    provider_id: str
    provider_display_name: typing.Optional[str] = None
    execution_mode: str
    catalog_revision: str
    entry_id: str
    model_name: str
    model_display_name: typing.Optional[str] = None
    controls: typing.Optional[typing.List[FrozenNativeControlSummary]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
