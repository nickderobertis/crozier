

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .associated_eim import AssociatedEim


class EimStatus(UniversalBaseModel):
    eid: str
    bootstrap_allowed: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="bootstrapAllowed"),
        pydantic.Field(
            alias="bootstrapAllowed",
            description="True when no Associated eIM is currently known for the eUICC, so AddInitialEim is coherent again.",
        ),
    ]
    """
    True when no Associated eIM is currently known for the eUICC, so AddInitialEim is coherent again.
    """

    eims: typing.List[AssociatedEim]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
