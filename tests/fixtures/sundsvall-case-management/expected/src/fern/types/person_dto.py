

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .stakeholder_dto import StakeholderDto


class PersonDto(StakeholderDto):
    """
    Person model
    """

    first_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName", description="The person's first name")
    ]
    """
    The person's first name
    """

    last_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName", description="The person's last name")
    ]
    """
    The person's last name
    """

    person_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="personId"),
        pydantic.Field(alias="personId", description="The person's id"),
    ] = None
    """
    The person's id
    """

    personal_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="personalNumber"),
        pydantic.Field(alias="personalNumber", description="The person's personal number"),
    ] = None
    """
    The person's personal number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
