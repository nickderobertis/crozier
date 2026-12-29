

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address_dto import AddressDto
from .stakeholder_dto_type import StakeholderDtoType


class StakeholderDto(UniversalBaseModel):
    """
    Stakeholder model
    """

    type: StakeholderDtoType = pydantic.Field()
    """
    The type of stakeholder
    """

    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A stakeholder can have one or more roles.
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(alias="phoneNumber", description="Stakeholder phone number"),
    ] = None
    """
    Stakeholder phone number
    """

    email_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="emailAddress"),
        pydantic.Field(alias="emailAddress", description="Stakeholder emailaddress"),
    ] = None
    """
    Stakeholder emailaddress
    """

    cellphone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cellphoneNumber"),
        pydantic.Field(alias="cellphoneNumber", description="Stakeholder cellphone number"),
    ] = None
    """
    Stakeholder cellphone number
    """

    addresses: typing.Optional[typing.List[AddressDto]] = pydantic.Field(default=None)
    """
    A stakeholder may have one or more addresses. For example one POSTAL_ADDRESS and another INVOICE_ADDRESS.
    """

    extra_parameters: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="extraParameters"),
        pydantic.Field(alias="extraParameters", description="The stakeholder's billing address"),
    ] = None
    """
    The stakeholder's billing address
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
