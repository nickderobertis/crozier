

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cost_cost_type import CostCostType
from .cost_other_sub_type import CostOtherSubType


class Cost(UniversalBaseModel):
    """
    A cost the applicant is applying for assistance with.
    """

    cost_type: typing_extensions.Annotated[
        typing.Optional[CostCostType],
        FieldMetadata(alias="costType"),
        pydantic.Field(alias="costType", description="The type of cost"),
    ] = None
    """
    The type of cost
    """

    applied_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="appliedAmount"),
        pydantic.Field(alias="appliedAmount", description="The amount applied for"),
    ] = None
    """
    The amount applied for
    """

    other_sub_type: typing_extensions.Annotated[
        typing.Optional[CostOtherSubType],
        FieldMetadata(alias="otherSubType"),
        pydantic.Field(alias="otherSubType", description="Sub type when the cost type is OTHER"),
    ] = None
    """
    Sub type when the cost type is OTHER
    """

    specification: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free text specification of the cost
    """

    recipient_or_period: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="recipientOrPeriod"),
        pydantic.Field(alias="recipientOrPeriod", description="Recipient of the cost or the period it covers"),
    ] = None
    """
    Recipient of the cost or the period it covers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
