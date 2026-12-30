

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleApiServiceconsumermanagementV1BillingConfig(UniversalBaseModel):
    """
    Describes the billing configuration for a new tenant project.
    """

    billing_account: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="billingAccount"),
        pydantic.Field(
            alias="billingAccount",
            description="Name of the billing account. For example `billingAccounts/012345-567890-ABCDEF`.",
        ),
    ] = None
    """
    Name of the billing account. For example `billingAccounts/012345-567890-ABCDEF`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
