

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .a2p_upgrade_lease_dto_type import A2PUpgradeLeaseDtoType


class A2PUpgradeLeaseDto(UniversalBaseModel):
    """
    ~
    """

    blocked: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ~
    """

    canceled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="~"),
    ] = None
    """
    ~
    """

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    invoice_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="invoiceId"), pydantic.Field(alias="invoiceId", description="~")
    ] = None
    """
    ~
    """

    next_billing: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="nextBilling"),
        pydantic.Field(alias="nextBilling", description="~"),
    ] = None
    """
    ~
    """

    packaged: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    prepaid_discount_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="prepaidDiscountId"),
        pydantic.Field(alias="prepaidDiscountId", description="~"),
    ] = None
    """
    ~
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    ~
    """

    type: typing.Optional[A2PUpgradeLeaseDtoType] = pydantic.Field(default=None)
    """
    ~
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="~"),
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
