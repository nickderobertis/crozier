

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_point_proto import GeostorePointProto


class RepositoryWebrefWikipediaGeocode(UniversalBaseModel):
    """
    Geocodes extracted from the wikijoins.
    """

    location: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    The location as extracted from the wikijoins.
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(alias="sourceUrl", description="The source contains the url field from the wikijoins."),
    ] = None
    """
    The source contains the url field from the wikijoins.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
