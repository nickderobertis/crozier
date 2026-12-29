

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .artifact import Artifact
from .data_quality import DataQuality
from .dataset_id import DatasetId
from .order_id import OrderId
from .sequence_result import SequenceResult
from .service_id import ServiceId
from .timestamp import Timestamp


class Dataset(UniversalBaseModel):
    dataset_id: DatasetId
    order_id: OrderId
    service_id: ServiceId
    dataset_tag: typing.Optional[str] = None
    created_at: Timestamp
    record_count: int
    artifact: Artifact
    data_quality: typing.Optional[DataQuality] = None
    records: typing.Optional[typing.List[SequenceResult]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
