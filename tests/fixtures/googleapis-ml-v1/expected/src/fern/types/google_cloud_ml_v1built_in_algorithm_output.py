

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1BuiltInAlgorithmOutput(UniversalBaseModel):
    """
    Represents output related to a built-in algorithm Job.
    """

    framework: typing.Optional[str] = pydantic.Field(default=None)
    """
    Framework on which the built-in algorithm was trained.
    """

    model_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelPath"),
        pydantic.Field(
            alias="modelPath",
            description="The Cloud Storage path to the `model/` directory where the training job saves the trained model. Only set for successful jobs that don't use hyperparameter tuning.",
        ),
    ] = None
    """
    The Cloud Storage path to the `model/` directory where the training job saves the trained model. Only set for successful jobs that don't use hyperparameter tuning.
    """

    python_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pythonVersion"),
        pydantic.Field(
            alias="pythonVersion", description="Python version on which the built-in algorithm was trained."
        ),
    ] = None
    """
    Python version on which the built-in algorithm was trained.
    """

    runtime_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="runtimeVersion"),
        pydantic.Field(
            alias="runtimeVersion",
            description="AI Platform runtime version on which the built-in algorithm was trained.",
        ),
    ] = None
    """
    AI Platform runtime version on which the built-in algorithm was trained.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
