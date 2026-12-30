

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .cloud_dest_mode import CloudDestMode
from .program import Program


class CloudDest(Program):
    """
    CloudDest mode and its parameters.
    """

    mode: CloudDestMode = pydantic.Field()
    """
    Type of program.
    """

    flask_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="flaskSize"),
        pydantic.Field(
            alias="flaskSize", description="Size of flask according to the definition in the I-300pro manual."
        ),
    ] = None
    """
    Size of flask according to the definition in the I-300pro manual.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
