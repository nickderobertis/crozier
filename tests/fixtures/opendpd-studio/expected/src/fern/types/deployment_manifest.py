

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fixed_point_report import FixedPointReport
from .fixed_point_spec import FixedPointSpec
from .golden_case import GoldenCase
from .software_provenance import SoftwareProvenance
from .tensor_format import TensorFormat
from .verification import Verification


class DeploymentManifest(UniversalBaseModel):
    created_at: typing.Optional[dt.datetime] = None
    files: typing.Dict[str, str]
    golden: typing.List[GoldenCase]
    hidden_size: int
    model_key: str
    report: FixedPointReport
    run_id: str
    schema_version: typing.Optional[int] = None
    software: SoftwareProvenance
    spec: FixedPointSpec
    tensors: typing.List[TensorFormat]
    verification: Verification
    weights_sha256: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
