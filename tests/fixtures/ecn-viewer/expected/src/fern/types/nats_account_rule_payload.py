

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nats_account_rule_payload_exports_item import NatsAccountRulePayloadExportsItem
from .nats_account_rule_payload_imports_item import NatsAccountRulePayloadImportsItem
from .nats_account_rule_payload_response_permissions import NatsAccountRulePayloadResponsePermissions


class NatsAccountRulePayload(UniversalBaseModel):
    """
    NATS account rule (authorization policy for an account)
    """

    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    info_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="infoUrl"), pydantic.Field(alias="infoUrl")
    ] = None
    max_connections: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxConnections"), pydantic.Field(alias="maxConnections")
    ] = None
    max_leaf_node_connections: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxLeafNodeConnections"),
        pydantic.Field(alias="maxLeafNodeConnections"),
    ] = None
    max_data: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxData"), pydantic.Field(alias="maxData")
    ] = None
    max_exports: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxExports"), pydantic.Field(alias="maxExports")
    ] = None
    max_imports: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxImports"), pydantic.Field(alias="maxImports")
    ] = None
    max_msg_payload: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxMsgPayload"), pydantic.Field(alias="maxMsgPayload")
    ] = None
    max_subscriptions: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxSubscriptions"), pydantic.Field(alias="maxSubscriptions")
    ] = None
    exports_allow_wildcards: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="exportsAllowWildcards"),
        pydantic.Field(alias="exportsAllowWildcards"),
    ] = None
    disallow_bearer: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="disallowBearer"), pydantic.Field(alias="disallowBearer")
    ] = None
    response_permissions: typing_extensions.Annotated[
        typing.Optional[NatsAccountRulePayloadResponsePermissions],
        FieldMetadata(alias="responsePermissions"),
        pydantic.Field(alias="responsePermissions"),
    ] = None
    resp_max: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="respMax"), pydantic.Field(alias="respMax")
    ] = None
    resp_ttl: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="respTtl"), pydantic.Field(alias="respTtl")
    ] = None
    imports: typing.Optional[typing.List[NatsAccountRulePayloadImportsItem]] = pydantic.Field(default=None)
    """
    Stream/service imports (NATS account policy)
    """

    exports: typing.Optional[typing.List[NatsAccountRulePayloadExportsItem]] = pydantic.Field(default=None)
    """
    Stream/service exports (NATS account policy)
    """

    mem_storage: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="memStorage"),
        pydantic.Field(alias="memStorage", description="JetStream memory storage limit in bytes"),
    ] = None
    """
    JetStream memory storage limit in bytes
    """

    disk_storage: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="diskStorage"),
        pydantic.Field(alias="diskStorage", description="JetStream disk storage limit in bytes"),
    ] = None
    """
    JetStream disk storage limit in bytes
    """

    streams: typing.Optional[int] = pydantic.Field(default=None)
    """
    JetStream max streams
    """

    consumer: typing.Optional[int] = pydantic.Field(default=None)
    """
    JetStream max consumers
    """

    max_ack_pending: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxAckPending"), pydantic.Field(alias="maxAckPending")
    ] = None
    mem_max_stream_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="memMaxStreamBytes"), pydantic.Field(alias="memMaxStreamBytes")
    ] = None
    disk_max_stream_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="diskMaxStreamBytes"), pydantic.Field(alias="diskMaxStreamBytes")
    ] = None
    max_bytes_required: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="maxBytesRequired"), pydantic.Field(alias="maxBytesRequired")
    ] = None
    tiered_limits: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="tieredLimits"),
        pydantic.Field(alias="tieredLimits"),
    ] = None
    pub_allow: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="pubAllow"), pydantic.Field(alias="pubAllow")
    ] = None
    pub_deny: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="pubDeny"), pydantic.Field(alias="pubDeny")
    ] = None
    sub_allow: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="subAllow"), pydantic.Field(alias="subAllow")
    ] = None
    sub_deny: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="subDeny"), pydantic.Field(alias="subDeny")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
