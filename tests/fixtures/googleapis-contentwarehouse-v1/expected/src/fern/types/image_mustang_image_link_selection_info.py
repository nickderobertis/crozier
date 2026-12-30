

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageMustangImageLinkSelectionInfo(UniversalBaseModel):
    """
    For detailed info, please see go/naive-image-selection
    """

    web_relevance_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="webRelevanceScore"),
        pydantic.Field(
            alias="webRelevanceScore",
            description="score calculated in image selection phase, higher imagelink_selection_score more relevant the link is related to the web page",
        ),
    ] = None
    """
    score calculated in image selection phase, higher imagelink_selection_score more relevant the link is related to the web page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
