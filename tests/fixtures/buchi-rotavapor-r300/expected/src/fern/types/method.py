

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .program import Program


class Method(Program):
    """
    Method mode and its parameters.
    """

    method_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="methodName"), pydantic.Field(alias="methodName", description="Method name.")
    ]
    """
    Method name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
