

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .indexing_url_pattern_url_tree_url_feature import IndexingUrlPatternUrlTreeUrlFeature


class IndexingUrlPatternUrlTreeUrlFeatures(UniversalBaseModel):
    feature: typing.Optional[typing.List[IndexingUrlPatternUrlTreeUrlFeature]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
