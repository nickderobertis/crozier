

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .focus_backend_device_raw_contact_id import FocusBackendDeviceRawContactId
from .focus_backend_other_contact_id import FocusBackendOtherContactId
from .focus_backend_secondary_contact_id import FocusBackendSecondaryContactId


class FocusBackendContactPointer(UniversalBaseModel):
    """
    A contact pointer that represents a contact (http://go/assistant-contact-id).
    """

    annotation_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="annotationId"),
        pydantic.Field(
            alias="annotationId",
            description="The annotation ID. Annotations are only allowed to point to annotations that do not themselves have a pointer (avoids any possibilty of loops). Cast this field to string in javascript to make it compile in js.",
        ),
    ] = None
    """
    The annotation ID. Annotations are only allowed to point to annotations that do not themselves have a pointer (avoids any possibilty of loops). Cast this field to string in javascript to make it compile in js.
    """

    device_raw_contact_id: typing_extensions.Annotated[
        typing.Optional[FocusBackendDeviceRawContactId],
        FieldMetadata(alias="deviceRawContactId"),
        pydantic.Field(
            alias="deviceRawContactId", description="The raw contact ID from an active mobile device of the user."
        ),
    ] = None
    """
    The raw contact ID from an active mobile device of the user.
    """

    focus_contact_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="focusContactId"),
        pydantic.Field(
            alias="focusContactId",
            description="The contact ID from the Focus backend. Cast this field to string in javascript to make it compile in js.",
        ),
    ] = None
    """
    The contact ID from the Focus backend. Cast this field to string in javascript to make it compile in js.
    """

    other_contact_id: typing_extensions.Annotated[
        typing.Optional[FocusBackendOtherContactId],
        FieldMetadata(alias="otherContactId"),
        pydantic.Field(
            alias="otherContactId",
            description="Additional contact ids that are not actively used to match contact pointers to contacts.",
        ),
    ] = None
    """
    Additional contact ids that are not actively used to match contact pointers to contacts.
    """

    secondary_id: typing_extensions.Annotated[
        typing.Optional[FocusBackendSecondaryContactId],
        FieldMetadata(alias="secondaryId"),
        pydantic.Field(
            alias="secondaryId",
            description="The secondary identifier of contact. It will be used when the primary ID doesn't match any contact.",
        ),
    ] = None
    """
    The secondary identifier of contact. It will be used when the primary ID doesn't match any contact.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
