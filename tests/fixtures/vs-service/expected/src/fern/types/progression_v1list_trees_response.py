

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .progression_v1talent_tree import ProgressionV1TalentTree


class ProgressionV1ListTreesResponse(UniversalBaseModel):
    trees: typing.Optional[typing.List[ProgressionV1TalentTree]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
