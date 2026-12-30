

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageExactBoostNavQuery(UniversalBaseModel):
    """
    Navboost query data.
    """

    confidence: typing.Optional[int] = pydantic.Field(default=None)
    """
    Associated confidence scores for the image for the query.
    """

    image_click_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="imageClickRank"),
        pydantic.Field(alias="imageClickRank", description="Click-based rank of the image for this query."),
    ] = None
    """
    Click-based rank of the image for this query.
    """

    nav_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="navFp"),
        pydantic.Field(alias="navFp", description="Query fingerprint."),
    ] = None
    """
    Query fingerprint.
    """

    nav_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="navQuery"),
        pydantic.Field(alias="navQuery", description="The normalized raw query text."),
    ] = None
    """
    The normalized raw query text.
    """

    referrer_docid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="referrerDocid"),
        pydantic.Field(
            alias="referrerDocid", description="List of all referrers, sorted by their rank (stored in Moosedog)."
        ),
    ] = None
    """
    List of all referrers, sorted by their rank (stored in Moosedog).
    """

    referrer_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="referrerRank"),
        pydantic.Field(alias="referrerRank", description="Rank of the current web doc referrer (stored in docjoins)."),
    ] = None
    """
    Rank of the current web doc referrer (stored in docjoins).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
