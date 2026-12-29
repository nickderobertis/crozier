

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .csv_issue import CsvIssue
from .csv_options import CsvOptions
from .dataset_import_defaults import DatasetImportDefaults


class CsvInspection(UniversalBaseModel):
    boundaries: typing.Optional[typing.Dict[str, typing.List[typing.Any]]] = None
    columns: typing.Optional[typing.List[str]] = None
    data_valid: typing.Optional[bool] = None
    issue_count: typing.Optional[int] = None
    issues: typing.Optional[typing.List[CsvIssue]] = None
    n_samples: typing.Optional[int] = None
    options: typing.Optional[CsvOptions] = None
    preview: typing.Optional[typing.List[typing.List[str]]] = None
    sha256: typing.Optional[str] = None
    split: typing.Optional[DatasetImportDefaults] = None
    split_counts: typing.Optional[typing.Dict[str, int]] = None
    valid: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
