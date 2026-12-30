

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_attributions_outgoing_attribution import ContentAttributionsOutgoingAttribution


class ContentAttributions(UniversalBaseModel):
    """
    The following protobuf is used to store an attribution from one page to (usually) one other page, giving credit for the content. This information is used during ranking to promote the attributed page. This protobuf is copied from a quality_contra::SelectedAttribution. See //quality/contra/authorship/attribution and https://qwiki.corp.google.com/display/Q/ContentTrackingContentAttribution.
    """

    freshdocs_outgoing: typing_extensions.Annotated[
        typing.Optional[typing.List[ContentAttributionsOutgoingAttribution]],
        FieldMetadata(alias="freshdocsOutgoing"),
        pydantic.Field(alias="freshdocsOutgoing", description="Selected outgoing attributions extracted on FreshDocs."),
    ] = None
    """
    Selected outgoing attributions extracted on FreshDocs.
    """

    offline_outgoing: typing_extensions.Annotated[
        typing.Optional[typing.List[ContentAttributionsOutgoingAttribution]],
        FieldMetadata(alias="offlineOutgoing"),
        pydantic.Field(
            alias="offlineOutgoing", description="Selected outgoing attributions extracted via offline MR jobs."
        ),
    ] = None
    """
    Selected outgoing attributions extracted via offline MR jobs.
    """

    online_outgoing: typing_extensions.Annotated[
        typing.Optional[typing.List[ContentAttributionsOutgoingAttribution]],
        FieldMetadata(alias="onlineOutgoing"),
        pydantic.Field(
            alias="onlineOutgoing", description="Selected outgoing attributions extracted online on Alexandria."
        ),
    ] = None
    """
    Selected outgoing attributions extracted online on Alexandria.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
