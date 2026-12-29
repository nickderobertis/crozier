

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class InterpretabilityResponse(UniversalBaseModel):
    """
    Response model for interpretability results.
    """

    explanation_text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable explanation
    """

    importance_regions: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = pydantic.Field(default=None)
    """
    List of important regions with bounding boxes
    """

    overlay_image_url: str = pydantic.Field()
    """
    URL to overlay visualization
    """

    saliency_map_url: str = pydantic.Field()
    """
    URL to saliency map image
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
