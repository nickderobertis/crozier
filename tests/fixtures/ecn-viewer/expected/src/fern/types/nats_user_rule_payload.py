

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nats_user_rule_payload_allowed_connection_types_item import NatsUserRulePayloadAllowedConnectionTypesItem
from .nats_user_rule_payload_times_item import NatsUserRulePayloadTimesItem


class NatsUserRulePayload(UniversalBaseModel):
    """
    NATS user rule (authorization policy for a user)
    """

    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    max_subscriptions: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxSubscriptions"), pydantic.Field(alias="maxSubscriptions")
    ] = None
    max_payload: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxPayload"), pydantic.Field(alias="maxPayload")
    ] = None
    max_data: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxData"), pydantic.Field(alias="maxData")
    ] = None
    bearer_token: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="bearerToken"), pydantic.Field(alias="bearerToken")
    ] = None
    proxy_required: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="proxyRequired"), pydantic.Field(alias="proxyRequired")
    ] = None
    allowed_connection_types: typing_extensions.Annotated[
        typing.Optional[typing.List[NatsUserRulePayloadAllowedConnectionTypesItem]],
        FieldMetadata(alias="allowedConnectionTypes"),
        pydantic.Field(alias="allowedConnectionTypes"),
    ] = None
    src: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Allowed client connection source IP/CIDR
    """

    times: typing.Optional[typing.List[NatsUserRulePayloadTimesItem]] = pydantic.Field(default=None)
    """
    Allowed time windows for connections
    """

    times_location: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timesLocation"), pydantic.Field(alias="timesLocation")
    ] = None
    resp_max: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="respMax"), pydantic.Field(alias="respMax")
    ] = None
    resp_ttl: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="respTtl"), pydantic.Field(alias="respTtl")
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
    tags: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
