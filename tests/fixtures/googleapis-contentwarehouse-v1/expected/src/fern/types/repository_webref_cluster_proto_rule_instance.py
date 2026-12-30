

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_cluster_proto_mid_list_rule_instance import RepositoryWebrefClusterProtoMidListRuleInstance
from .repository_webref_cluster_proto_relation_rule_instance import RepositoryWebrefClusterProtoRelationRuleInstance


class RepositoryWebrefClusterProtoRuleInstance(UniversalBaseModel):
    """
    When we apply a rule to define a particular cluster, we have a RuleInstance. Some kinds of rules for clusters define more than one cluster. In those rules we say things like "for each entity X with this property, we create a cluster where..."; each particular cluster that we create is the result of an *instance* of that rule, where the argument X has been bound to a particular entity (note that this also applies to rules that define only one cluster; in that case, there are no arguments). An entity that is part of a cluster plays a "role" in such a cluster. This message describes such an instantiation of a rule with a role and with concrete values for the arguments.
    """

    mid_list: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefClusterProtoMidListRuleInstance],
        FieldMetadata(alias="midList"),
        pydantic.Field(
            alias="midList",
            description="Exactly one of these *RuleInstance fields needs to be present for clusters which have not been merged; it selects the specific kind of rule instance. For merged clusters both fields may be present.",
        ),
    ] = None
    """
    Exactly one of these *RuleInstance fields needs to be present for clusters which have not been merged; it selects the specific kind of rule instance. For merged clusters both fields may be present.
    """

    relation: typing.Optional[typing.List[RepositoryWebrefClusterProtoRelationRuleInstance]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
