

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FatcatCompactTaxonomicClassificationCategory(UniversalBaseModel):
    """
    A taxonomic category. A classification consists of weight (totalling 1.0) distributed among one or more categories.
    """

    discrete_weight: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discreteWeight"),
        pydantic.Field(
            alias="discreteWeight",
            description="go/petacat-faq#how-should-i-interpret-classification-weights Discrete to reduce size. Range is [0,127], corresponding to [0.0,1.0].",
        ),
    ] = None
    """
    go/petacat-faq#how-should-i-interpret-classification-weights Discrete to reduce size. Range is [0,127], corresponding to [0.0,1.0].
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The category's ID, e.g. 20 for /Sports in the go/verticals4 taxonomy.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
