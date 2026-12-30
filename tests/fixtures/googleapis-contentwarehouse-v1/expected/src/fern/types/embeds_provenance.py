

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EmbedsProvenance(UniversalBaseModel):
    """
    This field records where the ItemScope was retrieved, if it was created via a web fetch.
    """

    annotation_blob: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="annotationBlob"),
        pydantic.Field(alias="annotationBlob", description="Annotation blob from Annotation Service."),
    ] = None
    """
    Annotation blob from Annotation Service.
    """

    canonical_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalUrl"),
        pydantic.Field(
            alias="canonicalUrl",
            description='Canonical url of the retrieved_url, if one was resolved during retrieval, for example, if a rel="canonical" link tag was provided in the retrieved web page.',
        ),
    ] = None
    """
    Canonical url of the retrieved_url, if one was resolved during retrieval, for example, if a rel="canonical" link tag was provided in the retrieved web page.
    """

    input_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inputUrl"),
        pydantic.Field(
            alias="inputUrl",
            description="The url originally passed in the PRS request, which should be used to re-discover the content. Note that this URL may be a forwarding service or link shortener (bit.ly), so it should not be assumed to be canonical, but should be used for navigation back to the original source of the itemscope.",
        ),
    ] = None
    """
    The url originally passed in the PRS request, which should be used to re-discover the content. Note that this URL may be a forwarding service or link shortener (bit.ly), so it should not be assumed to be canonical, but should be used for navigation back to the original source of the itemscope.
    """

    itemtype: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Contains exact types as parsed, whether or not we recognized that type at parse time. If an itemscope is created by merging SchemaOrg markup and open graph markup then the first itemtype would be schemaorg type, the second would be open graph and so on. example: http://schema.org/VideoObject, og:video.movie Plain text; usually a URL
    """

    retrieved_timestamp_msec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="retrievedTimestampMsec"),
        pydantic.Field(alias="retrievedTimestampMsec", description="The server retrieved timestamp (in msec)."),
    ] = None
    """
    The server retrieved timestamp (in msec).
    """

    retrieved_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="retrievedUrl"),
        pydantic.Field(
            alias="retrievedUrl",
            description="The final URL that was the actual source of the itemscope, after any redirects.",
        ),
    ] = None
    """
    The final URL that was the actual source of the itemscope, after any redirects.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
