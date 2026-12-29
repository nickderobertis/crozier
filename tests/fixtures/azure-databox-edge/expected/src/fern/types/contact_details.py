

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ContactDetails(UniversalBaseModel):
    """
    Contains all the contact details of the customer.
    """

    company_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="companyName"),
        pydantic.Field(alias="companyName", description="The name of the company."),
    ]
    """
    The name of the company.
    """

    contact_person: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="contactPerson"),
        pydantic.Field(alias="contactPerson", description="The contact person name."),
    ]
    """
    The contact person name.
    """

    email_list: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="emailList"),
        pydantic.Field(alias="emailList", description="The email list."),
    ]
    """
    The email list.
    """

    phone: str = pydantic.Field()
    """
    The phone number.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
