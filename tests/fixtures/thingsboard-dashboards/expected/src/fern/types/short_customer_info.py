

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .customer_id import CustomerId


class ShortCustomerInfo(UniversalBaseModel):
    customer_id: typing_extensions.Annotated[
        typing.Optional[CustomerId],
        FieldMetadata(alias="customerId"),
        pydantic.Field(alias="customerId", description="JSON object with the customer Id."),
    ] = None
    """
    JSON object with the customer Id.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the customer.
    """

    is_public: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPublic"), pydantic.Field(alias="isPublic")
    ] = None
    public: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
