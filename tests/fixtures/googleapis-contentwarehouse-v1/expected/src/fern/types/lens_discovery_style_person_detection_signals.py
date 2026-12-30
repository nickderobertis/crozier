

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lens_discovery_style_person_detection_signals_detected_person import (
    LensDiscoveryStylePersonDetectionSignalsDetectedPerson,
)
from .lens_discovery_style_person_detection_signals_version import LensDiscoveryStylePersonDetectionSignalsVersion


class LensDiscoveryStylePersonDetectionSignals(UniversalBaseModel):
    """
    This message holds bounding boxes of detected people in the image. Next ID: 3
    """

    detected_persons: typing_extensions.Annotated[
        typing.Optional[typing.List[LensDiscoveryStylePersonDetectionSignalsDetectedPerson]],
        FieldMetadata(alias="detectedPersons"),
        pydantic.Field(
            alias="detectedPersons",
            description="Information of all detected people in the image, sorted by decreasing size of the bounding box. We store a maximum of 10 detected people.",
        ),
    ] = None
    """
    Information of all detected people in the image, sorted by decreasing size of the bounding box. We store a maximum of 10 detected people.
    """

    version: typing.Optional[LensDiscoveryStylePersonDetectionSignalsVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
