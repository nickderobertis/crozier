

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metrics_mapping_links_value import MetricsMappingLinksValue
from .metrics_mapping_nodes_value import MetricsMappingNodesValue


class MetricsMapping(UniversalBaseModel):
    nodes: typing.Dict[str, MetricsMappingNodesValue]
    links: typing.Dict[str, MetricsMappingLinksValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
