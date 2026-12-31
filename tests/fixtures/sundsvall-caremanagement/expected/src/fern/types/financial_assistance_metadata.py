

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .type_option import TypeOption


class FinancialAssistanceMetadata(UniversalBaseModel):
    """
    Financial assistance type catalogue for the frontend dropdowns: income and cost types with labels, groups and the citizen flag.
    """

    income_types: typing_extensions.Annotated[
        typing.Optional[typing.List[TypeOption]],
        FieldMetadata(alias="incomeTypes"),
        pydantic.Field(alias="incomeTypes", description="The income types"),
    ] = None
    """
    The income types
    """

    cost_types: typing_extensions.Annotated[
        typing.Optional[typing.List[TypeOption]],
        FieldMetadata(alias="costTypes"),
        pydantic.Field(alias="costTypes", description="The cost types, grouped by their Mina-sidor form section"),
    ] = None
    """
    The cost types, grouped by their Mina-sidor form section
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
