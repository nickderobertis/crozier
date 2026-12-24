

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_external_analyze_request_sources_item_type_type import PostExternalAnalyzeRequestSourcesItemTypeType


class PostExternalAnalyzeRequestSourcesItemType(UniversalBaseModel):
    type: typing.Optional[PostExternalAnalyzeRequestSourcesItemTypeType] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
