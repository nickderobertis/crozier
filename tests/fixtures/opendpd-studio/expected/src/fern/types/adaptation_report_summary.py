

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AdaptationReportSummary(UniversalBaseModel):
    """
    One row of the reports list: enough to pick a report, never a number to compare.
    """

    device: str
    dimension: str
    evidence_met: bool
    generated_at: dt.datetime
    n_cells: int
    n_conditions: int
    n_without_number: int
    plan_sha256: str
    report_sha256: typing.Optional[str] = None
    set_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
