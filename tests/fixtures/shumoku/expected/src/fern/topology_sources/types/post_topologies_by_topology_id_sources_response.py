

import typing

from ...types.topology_data_source import TopologyDataSource
from .post_topologies_by_topology_id_sources_response_data_source_id import (
    PostTopologiesByTopologyIdSourcesResponseDataSourceId,
)

PostTopologiesByTopologyIdSourcesResponse = typing.Union[
    TopologyDataSource, PostTopologiesByTopologyIdSourcesResponseDataSourceId
]
