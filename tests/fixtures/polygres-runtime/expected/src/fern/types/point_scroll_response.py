

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .point_mapping import PointMapping


class PointScrollResponse(UniversalBaseModel):
    collection_id: str
    has_more: bool
    next_cursor: typing.Optional[str] = None
    points: typing.List[PointMapping]
    request_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
