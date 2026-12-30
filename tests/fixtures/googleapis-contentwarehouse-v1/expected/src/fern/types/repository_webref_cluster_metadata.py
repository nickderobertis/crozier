

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_cluster_proto_rule_instance import RepositoryWebrefClusterProtoRuleInstance


class RepositoryWebrefClusterMetadata(UniversalBaseModel):
    """
    Metadata about clusters. See go/webref-variants for details. Next available tag: 6.
    """

    is_set: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSet"),
        pydantic.Field(
            alias="isSet",
            description='If true, this entity is a synthetic entity created to represent a "set" in a cluster, i.e. to represent a set of entities (its children in the cluster graph) when we cannot disambiguate among them. This is similar to a KG Collection, but this is not in KG.',
        ),
    ] = None
    """
    If true, this entity is a synthetic entity created to represent a "set" in a cluster, i.e. to represent a set of entities (its children in the cluster graph) when we cannot disambiguate among them. This is similar to a KG Collection, but this is not in KG.
    """

    rule_instance: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefClusterProtoRuleInstance],
        FieldMetadata(alias="ruleInstance"),
        pydantic.Field(
            alias="ruleInstance",
            description="Explanation of where this cluster, and this entity, come from. All entities in a cluster have this, not just entities that have been created because of the cluster.",
        ),
    ] = None
    """
    Explanation of where this cluster, and this entity, come from. All entities in a cluster have this, not just entities that have been created because of the cluster.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
