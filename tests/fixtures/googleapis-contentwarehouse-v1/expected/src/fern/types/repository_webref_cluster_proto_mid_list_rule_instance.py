

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_cluster_proto_mid_list_rule import RepositoryWebrefClusterProtoMidListRule
from .repository_webref_cluster_proto_mid_list_rule_instance_role import (
    RepositoryWebrefClusterProtoMidListRuleInstanceRole,
)


class RepositoryWebrefClusterProtoMidListRuleInstance(UniversalBaseModel):
    """
    An instance of a "mid list" rule. Each "mid list" rule defines exactly one cluster.
    """

    role: typing.Optional[RepositoryWebrefClusterProtoMidListRuleInstanceRole] = None
    rule: typing.Optional[RepositoryWebrefClusterProtoMidListRule] = pydantic.Field(default=None)
    """
    The rule that this is an instance of. Required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
