

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_ref import FileRef
from .preprocessing_params import PreprocessingParams
from .split_spec import SplitSpec


class DatasetVersion(UniversalBaseModel):
    """
    One materialised data version (raw-v1 or a preprocessing result), in the
    directory layout the trainer reads (split CSV files).
    """

    base_version: typing.Optional[str] = None
    code_version: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    files: typing.Optional[typing.List[FileRef]] = None
    fit_range: typing.Optional[typing.List[typing.Any]] = None
    n_samples: int
    params: typing.Optional[PreprocessingParams] = None
    record: typing.Optional[typing.Dict[str, typing.Any]] = None
    sha256: typing.Optional[str] = None
    split: SplitSpec
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
