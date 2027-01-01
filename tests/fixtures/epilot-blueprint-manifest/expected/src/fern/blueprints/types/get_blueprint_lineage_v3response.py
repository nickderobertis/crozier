

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.lineage_entry import LineageEntry


class GetBlueprintLineageV3Response(UniversalBaseModel):
    total: typing.Optional[int] = None
    entries: typing.Optional[typing.List[LineageEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
