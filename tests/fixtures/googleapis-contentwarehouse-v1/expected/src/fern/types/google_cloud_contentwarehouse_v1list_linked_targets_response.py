

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1document_link import GoogleCloudContentwarehouseV1DocumentLink


class GoogleCloudContentwarehouseV1ListLinkedTargetsResponse(UniversalBaseModel):
    """
    Response message for DocumentLinkService.ListLinkedTargets.
    """

    document_links: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1DocumentLink]],
        FieldMetadata(alias="documentLinks"),
        pydantic.Field(alias="documentLinks", description="Target document-links."),
    ] = None
    """
    Target document-links.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.",
        ),
    ] = None
    """
    A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
