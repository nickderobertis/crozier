

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .crowding_per_doc_data_news_cluster import CrowdingPerDocDataNewsCluster


class CrowdingPerDocData(UniversalBaseModel):
    newscluster: typing.Optional[typing.List[CrowdingPerDocDataNewsCluster]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
