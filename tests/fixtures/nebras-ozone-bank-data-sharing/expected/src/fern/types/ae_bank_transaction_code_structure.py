

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeBankTransactionCodeStructure(UniversalBaseModel):
    """
    BankTransactionCode is mandatory (with code specifying the Domain, Family and SubFamily as per External Codes ISO20022) when the ProprietaryBankTransactionCode is absent.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specifies the Domain
    """

    domain_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="domainCode"),
        pydantic.Field(alias="domainCode", description="Specifies the Domain Code."),
    ] = None
    """
    Specifies the Domain Code.
    """

    family: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specifies the Family
    """

    family_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="familyCode"),
        pydantic.Field(alias="familyCode", description="Specifies the Family Code"),
    ] = None
    """
    Specifies the Family Code
    """

    sub_family: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subFamily"),
        pydantic.Field(alias="subFamily", description="Specifies the Sub-Family"),
    ] = None
    """
    Specifies the Sub-Family
    """

    sub_family_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subFamilyCode"),
        pydantic.Field(alias="subFamilyCode", description="Specifies the Sub-family Code"),
    ] = None
    """
    Specifies the Sub-family Code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
