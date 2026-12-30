

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_semantic_label_content_link_citation_target import GoodocSemanticLabelContentLinkCitationTarget
from .goodoc_semantic_label_content_link_in_volume_target import GoodocSemanticLabelContentLinkInVolumeTarget


class GoodocSemanticLabelContentLink(UniversalBaseModel):
    """
    If the label is for something that links to another piece of content (in this volume, outside, a url, a citation, etc.).
    """

    url_target: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="UrlTarget"),
        pydantic.Field(
            alias="UrlTarget",
            description="For URL labels, we note the url here directly (it's also available by grabbing all text symbols within the labeled span). SCHOLARLY_CITATION labels or even CAPTION labels may occasionally contain URLs.",
        ),
    ] = None
    """
    For URL labels, we note the url here directly (it's also available by grabbing all text symbols within the labeled span). SCHOLARLY_CITATION labels or even CAPTION labels may occasionally contain URLs.
    """

    citationtarget: typing.Optional[GoodocSemanticLabelContentLinkCitationTarget] = None
    involumetarget: typing.Optional[GoodocSemanticLabelContentLinkInVolumeTarget] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
