

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .additional_subscription_info_solace_deployed_environments_item import (
    AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItem,
)


class AdditionalSubscriptionInfo(UniversalBaseModel):
    subscription_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subscriptionId"),
        pydantic.Field(alias="subscriptionId", description="The UUID of the subscription"),
    ] = None
    """
    The UUID of the subscription
    """

    application_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationId"),
        pydantic.Field(alias="applicationId", description="The UUID of the application"),
    ] = None
    """
    The UUID of the application
    """

    application_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationName"),
        pydantic.Field(alias="applicationName", description="The name of the application"),
    ] = None
    """
    The name of the application
    """

    api_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiId"),
        pydantic.Field(alias="apiId", description="The unique identifier of the API."),
    ] = None
    """
    The unique identifier of the API.
    """

    is_solace_api: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isSolaceAPI"), pydantic.Field(alias="isSolaceAPI")
    ] = None
    solace_organization: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="solaceOrganization"), pydantic.Field(alias="solaceOrganization")
    ] = None
    solace_deployed_environments: typing_extensions.Annotated[
        typing.Optional[typing.List[AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItem]],
        FieldMetadata(alias="solaceDeployedEnvironments"),
        pydantic.Field(alias="solaceDeployedEnvironments"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
