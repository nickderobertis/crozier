

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_ssl_certificate_info import TrawlerSslCertificateInfo


class IndexingBadSslCertificate(UniversalBaseModel):
    """
    This protobuffer stores bad SSL certificate information for a canonical URL, and meant to be included in DocJoins and push to serving time.
    """

    bad_ssl_certificate: typing_extensions.Annotated[
        typing.Optional[TrawlerSslCertificateInfo],
        FieldMetadata(alias="badSslCertificate"),
        pydantic.Field(alias="badSslCertificate"),
    ] = None
    url_with_bad_ssl_certificate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="urlWithBadSslCertificate"),
        pydantic.Field(
            alias="urlWithBadSslCertificate",
            description="The URL where the bad SSL certificate really comes from. Present iff it is different from the source URL, i.e. a redirect target of the source URL).",
        ),
    ] = None
    """
    The URL where the bad SSL certificate really comes from. Present iff it is different from the source URL, i.e. a redirect target of the source URL).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
