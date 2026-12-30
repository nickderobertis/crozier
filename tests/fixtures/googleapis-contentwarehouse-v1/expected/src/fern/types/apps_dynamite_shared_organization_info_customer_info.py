

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_dynamite_customer_id import AppsDynamiteCustomerId


class AppsDynamiteSharedOrganizationInfoCustomerInfo(UniversalBaseModel):
    customer_id: typing_extensions.Annotated[
        typing.Optional[AppsDynamiteCustomerId], FieldMetadata(alias="customerId"), pydantic.Field(alias="customerId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
