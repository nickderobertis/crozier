

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .repository_webref_compact_flat_property_value import RepositoryWebrefCompactFlatPropertyValue
from .repository_webref_simplified_composite_doc import RepositoryWebrefSimplifiedCompositeDoc


class RepositoryWebrefEnricherDebugData(UniversalBaseModel):
    """
    Top level proto for enricher specific debug data that is only displayed in the Webref demo and should not be used for anything production-related. Next id: 4.
    """

    non_mid_properties: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefCompactFlatPropertyValue]],
        FieldMetadata(alias="nonMidProperties"),
        pydantic.Field(
            alias="nonMidProperties",
            description="Contains selected properties (from KG) whose values are not other entities (in which case they would be represented in link_info) but scalar values, possibly reachable through (multiple) CVTs.",
        ),
    ] = None
    """
    Contains selected properties (from KG) whose values are not other entities (in which case they would be represented in link_info) but scalar values, possibly reachable through (multiple) CVTs.
    """

    reference_page: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefSimplifiedCompositeDoc]],
        FieldMetadata(alias="referencePage"),
        pydantic.Field(
            alias="referencePage",
            description='This field contains reference pages for this entity. A reference page is a page that is highly topical for this entity, which can be used to mine additional information about this entity. Example reference pages for Apple Inc. would be the composite docs for "http://en.wikipedia.org/wiki/Apple_Inc." and http://www.apple.com. For actors or movies, you can also have the imdb page. Also see: http://go/refx-pages.',
        ),
    ] = None
    """
    This field contains reference pages for this entity. A reference page is a page that is highly topical for this entity, which can be used to mine additional information about this entity. Example reference pages for Apple Inc. would be the composite docs for "http://en.wikipedia.org/wiki/Apple_Inc." and http://www.apple.com. For actors or movies, you can also have the imdb page. Also see: http://go/refx-pages.
    """

    related_page: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefSimplifiedCompositeDoc]],
        FieldMetadata(alias="relatedPage"),
        pydantic.Field(
            alias="relatedPage",
            description="This field contains mined related pages for the entity. A related page is a page that is moderately topical for this entity (More details: http://shortn/_KCE0GfQlpJ). This is mainly used to mine additional information for entities which do not have reference pages Unlike reference pages, a single doc can be a related page for multiple mids.",
        ),
    ] = None
    """
    This field contains mined related pages for the entity. A related page is a page that is moderately topical for this entity (More details: http://shortn/_KCE0GfQlpJ). This is mainly used to mine additional information for entities which do not have reference pages Unlike reference pages, a single doc can be a related page for multiple mids.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefEnricherDebugData)
