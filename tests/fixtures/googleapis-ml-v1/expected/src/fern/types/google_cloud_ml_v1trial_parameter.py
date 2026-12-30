

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1TrialParameter(UniversalBaseModel):
    """
    A message representing a parameter to be tuned. Contains the name of the parameter and the suggested value to use for this trial.
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="floatValue"),
        pydantic.Field(alias="floatValue", description="Must be set if ParameterType is DOUBLE or DISCRETE."),
    ] = None
    """
    Must be set if ParameterType is DOUBLE or DISCRETE.
    """

    int_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intValue"),
        pydantic.Field(alias="intValue", description="Must be set if ParameterType is INTEGER"),
    ] = None
    """
    Must be set if ParameterType is INTEGER
    """

    parameter: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the parameter.
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="Must be set if ParameterTypeis CATEGORICAL"),
    ] = None
    """
    Must be set if ParameterTypeis CATEGORICAL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
