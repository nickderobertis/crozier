

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TravelRuleAddress(UniversalBaseModel):
    street: str = pydantic.Field()
    """
    Street address
    """

    city: str = pydantic.Field()
    """
    City
    """

    state: str = pydantic.Field()
    """
    State or province
    """

    postal_code: typing_extensions.Annotated[
        str, FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode", description="Postal or ZIP code")
    ]
    """
    Postal or ZIP code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
