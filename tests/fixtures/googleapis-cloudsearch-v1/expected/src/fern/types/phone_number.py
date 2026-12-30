

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .phone_number_type import PhoneNumberType


class PhoneNumber(UniversalBaseModel):
    """
    A person's Phone Number
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(alias="phoneNumber", description="The phone number of the person."),
    ] = None
    """
    The phone number of the person.
    """

    type: typing.Optional[PhoneNumberType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
