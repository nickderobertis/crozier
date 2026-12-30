

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanDocTagNewspaperSpecific(UniversalBaseModel):
    """
    Newspaper-specific fields.
    """

    article_roll_coords: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="articleRollCoords"),
        pydantic.Field(
            alias="articleRollCoords",
            description="Newspaper Article Roll Coordinates used to figure out the location of the article wrt the page. It is of the form x,y.",
        ),
    ] = None
    """
    Newspaper Article Roll Coordinates used to figure out the location of the article wrt the page. It is of the form x,y.
    """

    newspaper_date: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="newspaperDate"),
        pydantic.Field(alias="newspaperDate", description="Atlantis specific. Deprecated."),
    ] = None
    """
    Atlantis specific. Deprecated.
    """

    newspaper_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="newspaperName"), pydantic.Field(alias="newspaperName")
    ] = None
    newspaper_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="newspaperUrl"),
        pydantic.Field(alias="newspaperUrl", description="Atlantis specific. Deprecated."),
    ] = None
    """
    Atlantis specific. Deprecated.
    """

    publication_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicationDate"),
        pydantic.Field(
            alias="publicationDate",
            description="These fields are only populated for Santorini (newspapers on goovols) formatted newspapers, not for Atlantis: YYYY.MM.DD format.",
        ),
    ] = None
    """
    These fields are only populated for Santorini (newspapers on goovols) formatted newspapers, not for Atlantis: YYYY.MM.DD format.
    """

    publisher: typing.Optional[str] = pydantic.Field(default=None)
    """
    Atlantis specific. Deprecated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
