

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanDocTagCatalogSpecific(UniversalBaseModel):
    """
    catalog-specific fields.
    """

    latest: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is this the latest issue of this catalog series? This is required to filter results if the latest restrict is on.
    """

    publication_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="publicationDate"),
        pydantic.Field(
            alias="publicationDate",
            description='time_t date corresponding to the catalog publication date. Approximate when the catalog does not have an exact "date" of publication, e.g. For "Spring 2002", year, month and day are 2002, 03 and 21, respectivley. This value is used to compare catalog issues to determine the latest. The value is stored in seconds-since-epoch, 1/1/1970. This is not a problem for catalogs because we are not dealing with any catalogs from before the 70\'s.',
        ),
    ] = None
    """
    time_t date corresponding to the catalog publication date. Approximate when the catalog does not have an exact "date" of publication, e.g. For "Spring 2002", year, month and day are 2002, 03 and 21, respectivley. This value is used to compare catalog issues to determine the latest. The value is stored in seconds-since-epoch, 1/1/1970. This is not a problem for catalogs because we are not dealing with any catalogs from before the 70's.
    """

    publication_time_to_display: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicationTimeToDisplay"),
        pydantic.Field(
            alias="publicationTimeToDisplay",
            description='String to be displayed as catalog publication time, e.g. "Spring 2002".',
        ),
    ] = None
    """
    String to be displayed as catalog publication time, e.g. "Spring 2002".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
