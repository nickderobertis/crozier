

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApplyScoresResponse(UniversalBaseModel):
    status: str
    only_unscored: bool
    updated_ids: typing.Optional[typing.List[int]] = None
    updated_count: int
    skipped_ids: typing.Optional[typing.List[int]] = None
    skipped_count: int
    missing_ids: typing.Optional[typing.List[int]] = None
    missing_count: int
    reset_triggered: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
