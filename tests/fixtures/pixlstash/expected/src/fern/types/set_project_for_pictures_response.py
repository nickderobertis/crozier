

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SetProjectForPicturesResponse(UniversalBaseModel):
    status: str
    project_id: typing.Optional[int] = None
    mode: str
    updated_ids: typing.Optional[typing.List[int]] = None
    updated_count: int
    missing_ids: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
