

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceCitationUnionCatalog(UniversalBaseModel):
    """
    Create UnionCatalog as a group if we want to later add book level informations.
    """

    canonical_urlfp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="CanonicalUrlfp"), pydantic.Field(alias="CanonicalUrlfp")
    ] = None
    metadata_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MetadataUrl"),
        pydantic.Field(alias="MetadataUrl", description="url of catalog metadata file"),
    ] = None
    """
    url of catalog metadata file
    """

    num_libraries: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumLibraries"),
        pydantic.Field(
            alias="NumLibraries",
            description="Information about the number of libraries the citation appears. It should be useful for ranking.",
        ),
    ] = None
    """
    Information about the number of libraries the citation appears. It should be useful for ranking.
    """

    subject: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="Subject"),
        pydantic.Field(alias="Subject", description="Categories classification of the citation"),
    ] = None
    """
    Categories classification of the citation
    """

    url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Url"),
        pydantic.Field(alias="Url", description="UnionCatalog url to display to users"),
    ] = None
    """
    UnionCatalog url to display to users
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
