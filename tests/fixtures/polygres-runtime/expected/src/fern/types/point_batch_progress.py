

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PointBatchProgress(UniversalBaseModel):
    batch_number: int
    deleted_count: typing.Optional[int] = None
    inserted_count: typing.Optional[int] = None
    missing_count: typing.Optional[int] = None
    processed_count: int
    reactivated_count: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
