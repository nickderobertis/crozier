

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .focus_backend_contact_pointer import FocusBackendContactPointer


class QualityQrewriteRelationshipMemoryData(UniversalBaseModel):
    """
    Relationship->contact data provided by Assistant Memory.
    """

    contact_pointer: typing_extensions.Annotated[
        typing.Optional[FocusBackendContactPointer],
        FieldMetadata(alias="contactPointer"),
        pydantic.Field(alias="contactPointer", description="The contact pointer. See http://go/assistant-contact-id."),
    ] = None
    """
    The contact pointer. See http://go/assistant-contact-id.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contact name copied from UserAttribute.value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
