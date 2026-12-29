

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .audit_logging_settings import AuditLoggingSettings
from .vpc_settings import VpcSettings


class CustomerSettings(UniversalBaseModel):
    """
    Represents settings at a customer level.
    """

    audit_logging_settings: typing_extensions.Annotated[
        typing.Optional[AuditLoggingSettings],
        FieldMetadata(alias="auditLoggingSettings"),
        pydantic.Field(
            alias="auditLoggingSettings",
            description="Audit Logging settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.",
        ),
    ] = None
    """
    Audit Logging settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.
    """

    vpc_settings: typing_extensions.Annotated[
        typing.Optional[VpcSettings],
        FieldMetadata(alias="vpcSettings"),
        pydantic.Field(
            alias="vpcSettings",
            description="VPC SC settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.",
        ),
    ] = None
    """
    VPC SC settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
