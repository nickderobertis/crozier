

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fatcat_compact_rephil_clusters_cluster import FatcatCompactRephilClustersCluster


class FatcatCompactRephilClusters(UniversalBaseModel):
    cluster: typing.Optional[typing.List[FatcatCompactRephilClustersCluster]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
