

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .copley_personal_reference_personal_reference_type import CopleyPersonalReferencePersonalReferenceType


class CopleyPersonalReference(UniversalBaseModel):
    """
    Represents a reference made by a user that refers to some personal entity.
    """

    personal_reference_type: typing_extensions.Annotated[
        typing.Optional[CopleyPersonalReferencePersonalReferenceType],
        FieldMetadata(alias="personalReferenceType"),
        pydantic.Field(
            alias="personalReferenceType",
            description='The manner in which the entity was referenced (e.g. "my hotel", "the airport").',
        ),
    ] = None
    """
    The manner in which the entity was referenced (e.g. "my hotel", "the airport").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
