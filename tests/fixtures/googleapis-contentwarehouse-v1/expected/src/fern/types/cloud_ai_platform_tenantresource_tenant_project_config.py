

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_api_serviceconsumermanagement_v1billing_config import GoogleApiServiceconsumermanagementV1BillingConfig
from .google_api_serviceconsumermanagement_v1policy_binding import GoogleApiServiceconsumermanagementV1PolicyBinding


class CloudAiPlatformTenantresourceTenantProjectConfig(UniversalBaseModel):
    """
    The identity to configure a tenant project.
    """

    billing_config: typing_extensions.Annotated[
        typing.Optional[GoogleApiServiceconsumermanagementV1BillingConfig],
        FieldMetadata(alias="billingConfig"),
        pydantic.Field(
            alias="billingConfig",
            description="Input/Output [Required]. The billing account properties to create the tenant project.",
        ),
    ] = None
    """
    Input/Output [Required]. The billing account properties to create the tenant project.
    """

    folder: typing.Optional[str] = pydantic.Field(default=None)
    """
    Input/Output [Required]. The folder that holds tenant projects and folder-level permissions will be automatically granted to all tenant projects under the folder. Note: the valid folder format is `folders/{folder_number}`.
    """

    policy_bindings: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleApiServiceconsumermanagementV1PolicyBinding]],
        FieldMetadata(alias="policyBindings"),
        pydantic.Field(
            alias="policyBindings",
            description="Input/Output [Required]. The policy bindings that are applied to the tenant project during creation. At least one binding must have the role `roles/owner` with either `user` or `group` type.",
        ),
    ] = None
    """
    Input/Output [Required]. The policy bindings that are applied to the tenant project during creation. At least one binding must have the role `roles/owner` with either `user` or `group` type.
    """

    services: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Input/Output [Required]. The API services that are enabled on the tenant project during creation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
