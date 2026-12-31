

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .contact_method import ContactMethod


class ContactChannel(UniversalBaseModel):
    """
    ContactChannel model
    """

    contact_method: typing_extensions.Annotated[
        ContactMethod,
        FieldMetadata(alias="contactMethod"),
        pydantic.Field(alias="contactMethod", description="Method of contact"),
    ]
    """
    Method of contact
    """

    alias: str = pydantic.Field()
    """
    Alias for the destination
    """

    destination: str = pydantic.Field()
    """
    Point of destination
    """

    disabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Signal if channel should be used or not when sending message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
