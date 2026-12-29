

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_dynamite_shared_organization_info_consumer_info import AppsDynamiteSharedOrganizationInfoConsumerInfo
from .apps_dynamite_shared_organization_info_customer_info import AppsDynamiteSharedOrganizationInfoCustomerInfo


class AppsDynamiteSharedOrganizationInfo(UniversalBaseModel):
    """
    Contains info about the entity that something is, or is owned by.
    """

    consumer_info: typing_extensions.Annotated[
        typing.Optional[AppsDynamiteSharedOrganizationInfoConsumerInfo],
        FieldMetadata(alias="consumerInfo"),
        pydantic.Field(alias="consumerInfo"),
    ] = None
    customer_info: typing_extensions.Annotated[
        typing.Optional[AppsDynamiteSharedOrganizationInfoCustomerInfo],
        FieldMetadata(alias="customerInfo"),
        pydantic.Field(alias="customerInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
