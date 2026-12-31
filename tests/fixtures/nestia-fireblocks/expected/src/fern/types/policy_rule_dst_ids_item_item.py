

import typing

from .policy_src_or_dest_id import PolicySrcOrDestId
from .policy_src_or_dest_sub_type import PolicySrcOrDestSubType
from .policy_src_or_dest_type import PolicySrcOrDestType

PolicyRuleDstIdsItemItem = typing.Union[PolicySrcOrDestId, PolicySrcOrDestType, PolicySrcOrDestSubType]
