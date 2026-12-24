

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QueryFacets(UniversalBaseModel):
    """
    The facets of a query.
    """

    applied_facets: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="appliedFacets"),
        pydantic.Field(alias="appliedFacets", description="Facets that are already applied to the search."),
    ] = None
    """
    Facets that are already applied to the search.
    """

    available_facets: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="availableFacets"),
        pydantic.Field(alias="availableFacets", description="The unused and still available facets."),
    ] = None
    """
    The unused and still available facets.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
