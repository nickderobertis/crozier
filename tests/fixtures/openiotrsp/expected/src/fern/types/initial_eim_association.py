

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .associated_eim import AssociatedEim


class InitialEimAssociation(UniversalBaseModel):
    eid: str
    bootstrap_allowed: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="bootstrapAllowed"),
        pydantic.Field(alias="bootstrapAllowed", description="False after an Associated eIM has been recorded."),
    ]
    """
    False after an Associated eIM has been recorded.
    """

    eim: AssociatedEim

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
