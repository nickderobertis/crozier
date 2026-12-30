

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hardware_cost_entry import HardwareCostEntry
from .hardware_cost_report_protocol_id import HardwareCostReportProtocolId


class HardwareCostReport(UniversalBaseModel):
    comparison_notes: typing.Optional[typing.List[str]] = None
    entries: typing.List[HardwareCostEntry]
    missing: typing.Dict[str, str]
    notes: typing.List[str]
    protocol_id: typing.Optional[HardwareCostReportProtocolId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
