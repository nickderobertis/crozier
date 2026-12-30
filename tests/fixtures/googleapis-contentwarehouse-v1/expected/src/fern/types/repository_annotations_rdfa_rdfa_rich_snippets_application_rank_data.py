

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_annotations_rdfa_rdfa_rich_snippets_application_rank import (
    RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationRank,
)


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationRankData(UniversalBaseModel):
    playwright_category_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="playwrightCategoryId"),
        pydantic.Field(
            alias="playwrightCategoryId",
            description="Copied from the category_id field from Playwright docs. It helps decide which category to show in app ranking info.",
        ),
    ] = None
    """
    Copied from the category_id field from Playwright docs. It helps decide which category to show in app ranking info.
    """

    rank: typing.Optional[typing.List[RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationRank]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
