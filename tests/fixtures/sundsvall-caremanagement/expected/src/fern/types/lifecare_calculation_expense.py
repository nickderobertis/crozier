

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LifecareCalculationExpense(UniversalBaseModel):
    """
    An expense row on a Lifecare calculation.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The expense type
    """

    applied_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="appliedAmount"),
        pydantic.Field(alias="appliedAmount", description="The applied amount"),
    ] = None
    """
    The applied amount
    """

    approved_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="approvedAmount"),
        pydantic.Field(alias="approvedAmount", description="The approved amount"),
    ] = None
    """
    The approved amount
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
