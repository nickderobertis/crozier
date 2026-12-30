

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefWikipediaCategory(UniversalBaseModel):
    """
    Information about a Wikipedia category (typically at the bottom of the page).
    """

    category_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="categoryName"), pydantic.Field(alias="categoryName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
