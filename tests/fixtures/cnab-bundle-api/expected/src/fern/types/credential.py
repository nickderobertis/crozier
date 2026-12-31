

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Credential(UniversalBaseModel):
    """
    Defines a credential and where it should be placed
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A user-friendly description of this credential
    """

    env: typing.Optional[str] = pydantic.Field(default=None)
    """
    The environment variable name for this credential
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path inside the invocation image for mounting credentials
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether this credential must be supplied
    """

    apply_to: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="applyTo"),
        pydantic.Field(alias="applyTo", description="An optional list of actions handling this credential"),
    ] = None
    """
    An optional list of actions handling this credential
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
