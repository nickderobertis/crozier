

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .organization_policy_dto import OrganizationPolicyDto


class OrganizationDtoSystem(UniversalBaseModel):
    id: str
    name: str
    allow_quotation: typing_extensions.Annotated[
        bool, FieldMetadata(alias="allowQuotation"), pydantic.Field(alias="allowQuotation")
    ]
    allow_user_claim: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowUserClaim"), pydantic.Field(alias="allowUserClaim")
    ] = None
    type: float
    policies: typing.Optional[typing.List[OrganizationPolicyDto]] = None
    tax_ruleset_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taxRulesetId"), pydantic.Field(alias="taxRulesetId")
    ] = None
    public_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicUrl"), pydantic.Field(alias="publicUrl")
    ] = None
    address: typing.Optional[str] = None
    allow_pay_invoice: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowPayInvoice"), pydantic.Field(alias="allowPayInvoice")
    ] = None
    allow_pay_card: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowPayCard"), pydantic.Field(alias="allowPayCard")
    ] = None
    parent: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
