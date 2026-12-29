

import typing

from .range_int import RangeInt
from .replica_group_request import ReplicaGroupRequest

ServiceConfigurationRequestReplicas = typing.Union[typing.List[ReplicaGroupRequest], RangeInt, int, str]
