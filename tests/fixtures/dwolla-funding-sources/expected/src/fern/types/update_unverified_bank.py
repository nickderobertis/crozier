

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UpdateUnverifiedBank(UniversalBaseModel):
    """
    Request body for updating information of an unverified bank funding source
    """

    routing_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="routingNumber"), pydantic.Field(alias="routingNumber")
    ] = None
    account_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountNumber"), pydantic.Field(alias="accountNumber")
    ] = None
    bank_account_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bankAccountType"), pydantic.Field(alias="bankAccountType")
    ] = None
    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
