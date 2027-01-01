

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OrganizationTokenDto(UniversalBaseModel):
    id: str
    allow_confirm: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowConfirm"), pydantic.Field(alias="allowConfirm")
    ] = None
    allow_user_claim: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowUserClaim"), pydantic.Field(alias="allowUserClaim")
    ] = None
    allow_quotation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowQuotation"), pydantic.Field(alias="allowQuotation")
    ] = None
    hide_costs: typing_extensions.Annotated[bool, FieldMetadata(alias="hideCosts"), pydantic.Field(alias="hideCosts")]
    cost_breakdown: typing_extensions.Annotated[
        str, FieldMetadata(alias="costBreakdown"), pydantic.Field(alias="costBreakdown")
    ]
    name: str
    type: float
    hide_zero_values: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hideZeroValues"), pydantic.Field(alias="hideZeroValues")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
