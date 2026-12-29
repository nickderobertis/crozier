

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2namespaces_namespace_services_response_data_item_conditions_item import (
    GetApiV2NamespacesNamespaceServicesResponseDataItemConditionsItem,
)
from .get_api_v2namespaces_namespace_services_response_data_item_envs_item import (
    GetApiV2NamespacesNamespaceServicesResponseDataItemEnvsItem,
)


class GetApiV2NamespacesNamespaceServicesResponseDataItem(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    a unique string that represent id of the service
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    enum value ("workflow-service" or "namespace-service")
    """

    namespace: typing.Optional[str] = pydantic.Field(default=None)
    """
    the namespace of service belongs
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    name of the service
    """

    file_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="filePath"),
        pydantic.Field(alias="filePath", description="file path where this service is defined"),
    ] = None
    """
    file path where this service is defined
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    docker image of the service
    """

    cmd: typing.Optional[str] = pydantic.Field(default=None)
    """
    docker command
    """

    size: typing.Optional[str] = pydantic.Field(default=None)
    """
    can be 'large', 'medium' or 'small'
    """

    scale: typing.Optional[int] = pydantic.Field(default=None)
    """
    number from 0 to 9
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    error string when service failed to be scheduled, otherwise null
    """

    envs: typing.Optional[typing.List[GetApiV2NamespacesNamespaceServicesResponseDataItemEnvsItem]] = pydantic.Field(
        default=None
    )
    """
    environment variables used to exec the service
    """

    conditions: typing.Optional[typing.List[GetApiV2NamespacesNamespaceServicesResponseDataItemConditionsItem]] = (
        pydantic.Field(default=None)
    )
    """
    list of checks indicating the health checks of the service, null value means the service is not scheduled yet
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
