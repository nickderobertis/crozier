

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_cluster_proto_relation_rule import RepositoryWebrefClusterProtoRelationRule
from .repository_webref_cluster_proto_relation_rule_instance_role import (
    RepositoryWebrefClusterProtoRelationRuleInstanceRole,
)
from .repository_webref_webref_entity_id import RepositoryWebrefWebrefEntityId


class RepositoryWebrefClusterProtoRelationRuleInstance(UniversalBaseModel):
    """
    An instance of a "relation" rule. Each "relation" rule defines a number of clusters, one for each entity B that that has incoming links of a certain type R; all entities with an outgoing link to B of type R are part of that cluster.
    """

    role: typing.Optional[RepositoryWebrefClusterProtoRelationRuleInstanceRole] = None
    rule: typing.Optional[RepositoryWebrefClusterProtoRelationRule] = pydantic.Field(default=None)
    """
    The rule that this is an instance of. Required.
    """

    target: typing.Optional[RepositoryWebrefWebrefEntityId] = pydantic.Field(default=None)
    """
    The one entity that the links of type R point to. Required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
