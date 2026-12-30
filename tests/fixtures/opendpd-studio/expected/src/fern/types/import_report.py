

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .import_report_dataset_status import ImportReportDatasetStatus
from .import_report_kind import ImportReportKind


class ImportReport(UniversalBaseModel):
    dataset_id: str
    dataset_status: ImportReportDatasetStatus
    evaluate_command: str
    imported_runs: typing.Optional[typing.List[str]] = None
    kind: ImportReportKind
    missing: typing.Optional[typing.List[str]] = None
    note: str
    package_version: int
    run_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
