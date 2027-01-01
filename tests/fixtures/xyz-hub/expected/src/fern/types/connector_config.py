

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connector_config_connection_settings import ConnectorConfigConnectionSettings
from .connector_config_default_event_types_item import ConnectorConfigDefaultEventTypesItem
from .connector_config_remote_function import ConnectorConfigRemoteFunction
from .remote_function_config import RemoteFunctionConfig
from .storage_capabilities import StorageCapabilities


class ConnectorConfig(UniversalBaseModel):
    """
    A connector declaration.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the connector.
    """

    active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.
    """

    skip_auto_disable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="skipAutoDisable"),
        pydantic.Field(
            alias="skipAutoDisable",
            description="Whether to skip the automatic disabling of this connector even when being not healthy.",
        ),
    ] = None
    """
    Whether to skip the automatic disabling of this connector even when being not healthy.
    """

    trusted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.
    """

    params: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Arbitrary parameters to be provided to the remote function with the event.
    """

    capabilities: typing.Optional[StorageCapabilities] = None
    remote_functions: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, RemoteFunctionConfig]],
        FieldMetadata(alias="remoteFunctions"),
        pydantic.Field(
            alias="remoteFunctions",
            description="A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.",
        ),
    ] = None
    """
    A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.
    """

    remote_function: typing_extensions.Annotated[
        typing.Optional[ConnectorConfigRemoteFunction],
        FieldMetadata(alias="remoteFunction"),
        pydantic.Field(
            alias="remoteFunction", description="This property has been deprecated, please use remoteFunctions instead."
        ),
    ] = None
    """
    This property has been deprecated, please use remoteFunctions instead.
    """

    connection_settings: typing_extensions.Annotated[
        typing.Optional[ConnectorConfigConnectionSettings],
        FieldMetadata(alias="connectionSettings"),
        pydantic.Field(alias="connectionSettings", description="The connection and throttling settings."),
    ] = None
    """
    The connection and throttling settings.
    """

    default_event_types: typing_extensions.Annotated[
        typing.Optional[typing.List[ConnectorConfigDefaultEventTypesItem]],
        FieldMetadata(alias="defaultEventTypes"),
        pydantic.Field(
            alias="defaultEventTypes",
            description='The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.',
        ),
    ] = None
    """
    The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.
    """

    contact_emails: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="contactEmails"),
        pydantic.Field(
            alias="contactEmails",
            description="A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.",
        ),
    ] = None
    """
    A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
