

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConfigurationRobot(UniversalBaseModel):
    implementation: str = pydantic.Field()
    """
    The name of the implementation that should be used.
    Use "auto" to autodetect when embedded.
    """

    implementation_specific_config: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="implementationSpecificConfig"),
        pydantic.Field(alias="implementationSpecificConfig"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
