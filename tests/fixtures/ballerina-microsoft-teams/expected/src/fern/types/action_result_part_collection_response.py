

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .action_result_part import ActionResultPart
from .base_collection_pagination_count_response import BaseCollectionPaginationCountResponse


class ActionResultPartCollectionResponse(BaseCollectionPaginationCountResponse):
    value: typing.Optional[typing.List[ActionResultPart]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
