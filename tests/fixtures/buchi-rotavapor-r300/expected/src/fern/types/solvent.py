

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .program import Program


class Solvent(Program):
    """
    Manual mode parameters.
    """

    solvent_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="solventName"), pydantic.Field(alias="solventName", description="Solvent name.")
    ]
    """
    Solvent name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
