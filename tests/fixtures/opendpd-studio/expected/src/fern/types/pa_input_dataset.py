

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pa_input_dataset_kind import PaInputDatasetKind


class PaInputDataset(UniversalBaseModel):
    bandwidth_hz: float
    csv_url: str
    dataset_id: typing.Optional[str] = None
    dataset_name: typing.Optional[str] = None
    iq_sha256: str
    kind: typing.Optional[PaInputDatasetKind] = None
    metadata_url: str
    n_samples: int
    name: str
    sample_rate_hz: float
    signal_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
