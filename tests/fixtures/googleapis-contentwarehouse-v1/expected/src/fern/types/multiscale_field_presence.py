

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .multiscale_field_presence_well_defined import MultiscaleFieldPresenceWellDefined


class MultiscaleFieldPresence(UniversalBaseModel):
    """
    Defines the presence of a field. This can help distinguish between empty vs. not-present annotations.
    """

    present: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the field (data field or pointer) is defined.
    """

    well_defined: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresenceWellDefined],
        FieldMetadata(alias="wellDefined"),
        pydantic.Field(alias="wellDefined"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
