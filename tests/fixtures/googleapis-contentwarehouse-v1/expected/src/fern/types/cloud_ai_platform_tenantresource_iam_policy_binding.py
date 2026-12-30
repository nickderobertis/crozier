

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_ai_platform_tenantresource_iam_policy_binding_resource_type import (
    CloudAiPlatformTenantresourceIamPolicyBindingResourceType,
)


class CloudAiPlatformTenantresourceIamPolicyBinding(UniversalBaseModel):
    """
    The dynamic IAM bindings to be granted after tenant projects are created.
    """

    members: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Input/Output [Required]. The member service accounts with the roles above. Note: placeholders are same as the resource above.
    """

    resource: typing.Optional[str] = pydantic.Field(default=None)
    """
    Input/Output [Required]. The resource name that will be accessed by members, which also depends on resource_type. Note: placeholders are supported in resource names. For example, ${tpn} will be used when the tenant project number is not ready.
    """

    resource_type: typing_extensions.Annotated[
        typing.Optional[CloudAiPlatformTenantresourceIamPolicyBindingResourceType],
        FieldMetadata(alias="resourceType"),
        pydantic.Field(
            alias="resourceType",
            description="Input/Output [Required]. Specifies the type of resource that will be accessed by members.",
        ),
    ] = None
    """
    Input/Output [Required]. Specifies the type of resource that will be accessed by members.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Input/Output [Required]. The role for members below.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
