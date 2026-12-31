

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SolTransactionDataTransactionMessageHeader(UniversalBaseModel):
    """
    Header of the transaction message
    """

    num_readonly_signed_accounts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numReadonlySignedAccounts"),
        pydantic.Field(alias="numReadonlySignedAccounts", description="Number of readonly signed accounts"),
    ] = None
    """
    Number of readonly signed accounts
    """

    num_readonly_unsigned_accounts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numReadonlyUnsignedAccounts"),
        pydantic.Field(alias="numReadonlyUnsignedAccounts", description="Number of readonly unsigned accounts"),
    ] = None
    """
    Number of readonly unsigned accounts
    """

    num_required_signatures: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numRequiredSignatures"),
        pydantic.Field(alias="numRequiredSignatures", description="Number of required signatures"),
    ] = None
    """
    Number of required signatures
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
