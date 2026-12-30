

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_orbit_orbit_image_intent_image_intent import QualityOrbitOrbitImageIntentImageIntent
from .quality_orbit_orbit_image_intent_missing_inputs_item import QualityOrbitOrbitImageIntentMissingInputsItem


class QualityOrbitOrbitImageIntent(UniversalBaseModel):
    """
    Stores information for a single image-only orbit intent. See go/orbit-for-images-v2 for more details.
    """

    image_intent: typing_extensions.Annotated[
        typing.Optional[QualityOrbitOrbitImageIntentImageIntent],
        FieldMetadata(alias="imageIntent"),
        pydantic.Field(alias="imageIntent", description="Intent of this proto instance."),
    ] = None
    """
    Intent of this proto instance.
    """

    missing_inputs: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityOrbitOrbitImageIntentMissingInputsItem]],
        FieldMetadata(alias="missingInputs"),
        pydantic.Field(alias="missingInputs"),
    ] = None
    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score of the intent.
    """

    trigger: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the intent triggered with the default threshold or not.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
