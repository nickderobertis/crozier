

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MasterProfileBasics(UniversalBaseModel):
    """
    All properties are required when writing — this object is validated strictly.
    """

    full_name: typing_extensions.Annotated[str, FieldMetadata(alias="fullName"), pydantic.Field(alias="fullName")]
    role: str
    headline: str
    email: str = pydantic.Field()
    """
    Must be a valid email address. An empty string is rejected.
    """

    phone: str = pydantic.Field()
    """
    Must contain exactly 10 digits once non-digit characters are ignored, so `"9876543210"` and
    `"(987) 654-3210"` both pass. The value is stored as sent — it is not reformatted — and an
    empty string is rejected.
    """

    location: str
    link_email: typing_extensions.Annotated[bool, FieldMetadata(alias="linkEmail"), pydantic.Field(alias="linkEmail")]
    link_phone: typing_extensions.Annotated[bool, FieldMetadata(alias="linkPhone"), pydantic.Field(alias="linkPhone")]
    link_location: typing_extensions.Annotated[
        bool, FieldMetadata(alias="linkLocation"), pydantic.Field(alias="linkLocation")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
