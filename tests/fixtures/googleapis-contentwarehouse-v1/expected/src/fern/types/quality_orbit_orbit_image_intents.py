

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_orbit_orbit_image_intent import QualityOrbitOrbitImageIntent
from .quality_orbit_orbit_image_intents_version import QualityOrbitOrbitImageIntentsVersion


class QualityOrbitOrbitImageIntents(UniversalBaseModel):
    """
    Image-only orbit intents (See: go/orbit-for-images-v2)
    """

    intents: typing.Optional[typing.List[QualityOrbitOrbitImageIntent]] = pydantic.Field(default=None)
    """
    Intents with non-trivial scores.
    """

    is_partial: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPartial"),
        pydantic.Field(
            alias="isPartial",
            description="Used to control merging behavior: partial protos will always be merged with current, while full protos will completely replace older versions.",
        ),
    ] = None
    """
    Used to control merging behavior: partial protos will always be merged with current, while full protos will completely replace older versions.
    """

    version: typing.Optional[QualityOrbitOrbitImageIntentsVersion] = pydantic.Field(default=None)
    """
    Represents the version. Filled in Amarna (main version controller).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
