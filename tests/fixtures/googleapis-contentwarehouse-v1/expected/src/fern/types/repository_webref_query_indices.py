

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefQueryIndices(UniversalBaseModel):
    """
    Identifies a set of NavBoost queries in the CompositeDoc. Typically these queries were collapsed by WebRef into a single query and they were treated by the annotator as equivalent. They all contain the same mentions (at the same offsets).
    """

    features_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="featuresIndex"),
        pydantic.Field(
            alias="featuresIndex",
            description="The set of indices in the NavBoostQuery::features() array that belong to the collapsed features.",
        ),
    ] = None
    """
    The set of indices in the NavBoostQuery::features() array that belong to the collapsed features.
    """

    queries_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="queriesIndex"),
        pydantic.Field(
            alias="queriesIndex", description="The index of the query in NavBoostDocument::queries() array."
        ),
    ] = None
    """
    The index of the query in NavBoostDocument::queries() array.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
