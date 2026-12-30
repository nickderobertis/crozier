

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .payment_method_type import PaymentMethodType


class PaymentMethod(UniversalBaseModel):
    """
    Payment information.
    """

    type: typing.Optional[PaymentMethodType] = pydantic.Field(default=None)
    """
    Payment type.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name for custom payment method with type MANUAL.
    """

    online: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is payment online.
    """

    provider_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerType"),
        pydantic.Field(alias="providerType", description="Payment provider type."),
    ] = None
    """
    Payment provider type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
