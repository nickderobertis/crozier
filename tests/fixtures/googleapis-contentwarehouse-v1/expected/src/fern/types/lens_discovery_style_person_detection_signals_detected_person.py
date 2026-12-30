

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_bounding_box import LensDiscoveryStyleBoundingBox


class LensDiscoveryStylePersonDetectionSignalsDetectedPerson(UniversalBaseModel):
    """
    Holds information about a detected person in the image.
    """

    bounding_box: typing_extensions.Annotated[
        typing.Optional[LensDiscoveryStyleBoundingBox],
        FieldMetadata(alias="boundingBox"),
        pydantic.Field(alias="boundingBox", description="Bounding box of the detected person."),
    ] = None
    """
    Bounding box of the detected person.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
