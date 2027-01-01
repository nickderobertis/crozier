

import typing

from .add_topology_source_data_source_id import AddTopologySourceDataSourceId
from .add_topology_source_type import AddTopologySourceType

AddTopologySource = typing.Union[AddTopologySourceDataSourceId, AddTopologySourceType]
