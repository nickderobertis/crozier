

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .youtube_discovery_legos_legos_annotation import YoutubeDiscoveryLegosLegosAnnotation


class YoutubeDiscoveryLegosLegosAnnotations(UniversalBaseModel):
    """
    A collection of annotations returned by Legos for a document.
    """

    annotations: typing.Optional[typing.List[YoutubeDiscoveryLegosLegosAnnotation]] = pydantic.Field(default=None)
    """
    The annotations for this document. For a given (entity, relationship type) pair, there will be at most one annotation. The list has no particular order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
