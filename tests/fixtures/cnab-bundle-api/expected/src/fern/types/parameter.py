

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .parameter_destination import ParameterDestination


class Parameter(UniversalBaseModel):
    """
    A parameter that can be passed into the invocation image
    """

    definition: str = pydantic.Field()
    """
    The name of a definition describing the schema
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A user-friendly description of this parameter
    """

    destination: ParameterDestination
    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether this parameter must be supplied
    """

    apply_to: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="applyTo"),
        pydantic.Field(alias="applyTo", description="An optional list of actions handling this parameter"),
    ] = None
    """
    An optional list of actions handling this parameter
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
