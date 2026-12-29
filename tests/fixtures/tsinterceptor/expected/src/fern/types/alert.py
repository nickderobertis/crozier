

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alert_origin import AlertOrigin


class Alert(UniversalBaseModel):
    alert_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="alertId"),
        pydantic.Field(alias="alertId", description="Unique identifier for the alert"),
    ]
    """
    Unique identifier for the alert
    """

    message_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="messageId"),
        pydantic.Field(alias="messageId", description="ID of the message that triggered this alert"),
    ]
    """
    ID of the message that triggered this alert
    """

    policy_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="policyId"),
        pydantic.Field(alias="policyId", description="ID of the policy that triggered this alert"),
    ]
    """
    ID of the policy that triggered this alert
    """

    filter_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="filterName"),
        pydantic.Field(alias="filterName", description="Name of the filter that triggered this alert"),
    ]
    """
    Name of the filter that triggered this alert
    """

    origin: typing.Optional[AlertOrigin] = pydantic.Field(default=None)
    """
    Origin of the message that triggered this alert
    """

    redactions: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Any redacted fields from the message
    """

    timestamp: dt.datetime = pydantic.Field()
    """
    When the alert was triggered
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="When the alert was created"),
    ]
    """
    When the alert was created
    """

    seen_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="seenAt"),
        pydantic.Field(alias="seenAt", description="When the alert was marked as seen"),
    ] = None
    """
    When the alert was marked as seen
    """

    policy_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="policyName"),
        pydantic.Field(alias="policyName", description="Name of the policy that triggered this alert"),
    ]
    """
    Name of the policy that triggered this alert
    """

    policy_severity: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="policySeverity"),
        pydantic.Field(alias="policySeverity", description="Severity level of the policy"),
    ]
    """
    Severity level of the policy
    """

    server_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="serverId"),
        pydantic.Field(alias="serverId", description="ID of the server that generated the message"),
    ]
    """
    ID of the server that generated the message
    """

    client_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="clientId"),
        pydantic.Field(alias="clientId", description="ID of the client that generated the message"),
    ]
    """
    ID of the client that generated the message
    """

    client_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="clientType"),
        pydantic.Field(alias="clientType", description="Type of the client that generated the message"),
    ]
    """
    Type of the client that generated the message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
