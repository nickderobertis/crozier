

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BundleOutput(UniversalBaseModel):
    """
    A value produced by running an invocation image
    """

    definition: str = pydantic.Field()
    """
    The name of a definition describing the schema
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A user-friendly description of this output
    """

    path: str = pydantic.Field()
    """
    The path inside the invocation image where output is written
    """

    apply_to: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="applyTo"),
        pydantic.Field(alias="applyTo", description="An optional list of actions producing this output"),
    ] = None
    """
    An optional list of actions producing this output
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
