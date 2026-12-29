

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PersonName(UniversalBaseModel):
    """
    The properties of a person being matched in a Confirmation of Payee request. `fullName` is mandatory, `firstName` and `lastName` can be omitted if not collected by the TPP.
    """

    full_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="fullName"),
        pydantic.Field(
            alias="fullName", description="The full name of the person submitted in a Confirmation of Payee request"
        ),
    ]
    """
    The full name of the person submitted in a Confirmation of Payee request
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstName"),
        pydantic.Field(
            alias="firstName", description="The first name of the person submitted in a Confirmation of Payee request."
        ),
    ] = None
    """
    The first name of the person submitted in a Confirmation of Payee request.
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastName"),
        pydantic.Field(
            alias="lastName", description="The last name of the person submitted in a Confirmation of Payee request."
        ),
    ] = None
    """
    The last name of the person submitted in a Confirmation of Payee request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
