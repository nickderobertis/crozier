

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1StudyConfigParameterSpecDoubleValueSpec(UniversalBaseModel):
    max_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxValue"),
        pydantic.Field(
            alias="maxValue", description="Must be specified if type is `DOUBLE`. Maximum value of the parameter."
        ),
    ] = None
    """
    Must be specified if type is `DOUBLE`. Maximum value of the parameter.
    """

    min_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minValue"),
        pydantic.Field(
            alias="minValue", description="Must be specified if type is `DOUBLE`. Minimum value of the parameter."
        ),
    ] = None
    """
    Must be specified if type is `DOUBLE`. Minimum value of the parameter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
