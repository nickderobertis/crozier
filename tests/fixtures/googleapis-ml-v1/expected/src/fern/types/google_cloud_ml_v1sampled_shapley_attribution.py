

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1SampledShapleyAttribution(UniversalBaseModel):
    """
    An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features.
    """

    num_paths: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numPaths"),
        pydantic.Field(
            alias="numPaths",
            description="The number of feature permutations to consider when approximating the Shapley values.",
        ),
    ] = None
    """
    The number of feature permutations to consider when approximating the Shapley values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
