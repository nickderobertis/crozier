

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BusinessName(UniversalBaseModel):
    """
    The properties of a business submitted in a Confirmation of Payee request.
    """

    business_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="businessName"),
        pydantic.Field(
            alias="businessName", description="The name of a business submitted in a Confirmation of Payee request."
        ),
    ]
    """
    The name of a business submitted in a Confirmation of Payee request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
