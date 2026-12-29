

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScamCoscamConjunction(UniversalBaseModel):
    """
    ////////////////////////////////////////////////////////////////////////////// Conjunction: a single AND clause that contains multiple disjunctions.
    """

    disjunction_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="disjunctionId"),
        pydantic.Field(
            alias="disjunctionId",
            description="disjunction_id / is_positive *MUST* have the same length. They specify a set of disjunctions that make up this conjunction. The conjunction will be active iff *all* of the positive disjunctions are active and *all* of the negative disjunctions are inactive.",
        ),
    ] = None
    """
    disjunction_id / is_positive *MUST* have the same length. They specify a set of disjunctions that make up this conjunction. The conjunction will be active iff *all* of the positive disjunctions are active and *all* of the negative disjunctions are inactive.
    """

    is_positive: typing_extensions.Annotated[
        typing.Optional[typing.List[bool]], FieldMetadata(alias="isPositive"), pydantic.Field(alias="isPositive")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
