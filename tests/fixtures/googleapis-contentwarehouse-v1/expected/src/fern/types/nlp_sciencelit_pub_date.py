

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSciencelitPubDate(UniversalBaseModel):
    """
    Pubdate extracted from PMC article metadata.
    """

    date_str: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dateStr"), pydantic.Field(alias="dateStr")
    ] = None
    pub_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pubType"),
        pydantic.Field(alias="pubType", description='"ppub" for a print ISSN and "epub" for an electronic ISSN.'),
    ] = None
    """
    "ppub" for a print ISSN and "epub" for an electronic ISSN.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
