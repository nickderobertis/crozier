

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CloudAiPlatformTenantresourceInfraSpannerConfigCreateDatabaseOptions(UniversalBaseModel):
    """
    The options to create a spanner database. KMS key access audit logging and AxT logging will be associated with the given resource name, resource type and service name. Please ensure to give right options to enable correct audit logging and AxT logging.
    """

    cmek_cloud_resource_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cmekCloudResourceName"),
        pydantic.Field(
            alias="cmekCloudResourceName",
            description="The cloud resource name for the CMEK encryption. For example, projects//locations/",
        ),
    ] = None
    """
    The cloud resource name for the CMEK encryption. For example, projects//locations/
    """

    cmek_cloud_resource_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cmekCloudResourceType"),
        pydantic.Field(
            alias="cmekCloudResourceType",
            description="The cloud resource type for the CMEK encryption. For example, contentwarehouse.googleapis.com/Location",
        ),
    ] = None
    """
    The cloud resource type for the CMEK encryption. For example, contentwarehouse.googleapis.com/Location
    """

    cmek_service_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cmekServiceName"),
        pydantic.Field(
            alias="cmekServiceName",
            description="The service name for the CMEK encryption. For example, contentwarehouse.googleapis.com",
        ),
    ] = None
    """
    The service name for the CMEK encryption. For example, contentwarehouse.googleapis.com
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
