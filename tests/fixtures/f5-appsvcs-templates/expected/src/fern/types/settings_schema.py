

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsSchema(UniversalBaseModel):
    """
    JSON Schema for FAST Settings
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of Settings: JSON object.
    """

    properties: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Schema of all possible Settings.
    """

    required: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of required Settings.
    """

    dependencies: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Description of dependencies.
    """

    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    definitions: typing.Optional[typing.Dict[str, typing.Any]] = None
    schema_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="$schema"), pydantic.Field(alias="$schema")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
