

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlogPerDocDataOutlinks(UniversalBaseModel):
    """
    Resolved url and site spamscore for outlinks in updates (aka microposts).
    """

    aggregation_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aggregationFp"),
        pydantic.Field(
            alias="aggregationFp",
            description="Representative id for an equivalence class of URLs. E.g. http://youtube.com/watch?v=12 and http://youtube.com/watch?v=12&feature=related have the same aggregation id since they're effectively the same webpage",
        ),
    ] = None
    """
    Representative id for an equivalence class of URLs. E.g. http://youtube.com/watch?v=12 and http://youtube.com/watch?v=12&feature=related have the same aggregation id since they're effectively the same webpage
    """

    resolved_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resolvedUrl"), pydantic.Field(alias="resolvedUrl")
    ] = None
    site_spam_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="siteSpamScore"), pydantic.Field(alias="siteSpamScore")
    ] = None
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
