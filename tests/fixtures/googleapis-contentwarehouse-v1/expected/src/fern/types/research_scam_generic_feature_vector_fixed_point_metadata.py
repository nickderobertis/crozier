

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScamGenericFeatureVectorFixedPointMetadata(UniversalBaseModel):
    """
    Metadata that may be populated if this GFV was transformed into fixed-point from a floating-point GFV.
    """

    squared_l2norm: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="squaredL2Norm"),
        pydantic.Field(
            alias="squaredL2Norm",
            description="The squared L2 norm of the original (pre-fixed-point transformation) GFV. Used for computing squared L2 distance.",
        ),
    ] = None
    """
    The squared L2 norm of the original (pre-fixed-point transformation) GFV. Used for computing squared L2 distance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
