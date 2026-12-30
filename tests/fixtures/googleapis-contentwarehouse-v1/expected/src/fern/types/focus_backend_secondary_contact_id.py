

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .focus_backend_contact_detail_hash import FocusBackendContactDetailHash


class FocusBackendSecondaryContactId(UniversalBaseModel):
    """
    The secondary ID of a contact.
    """

    contact_detail_hash: typing_extensions.Annotated[
        typing.Optional[typing.List[FocusBackendContactDetailHash]],
        FieldMetadata(alias="contactDetailHash"),
        pydantic.Field(
            alias="contactDetailHash",
            description="The hashes of the contact details (e.g. phone number and email address).",
        ),
    ] = None
    """
    The hashes of the contact details (e.g. phone number and email address).
    """

    contact_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contactName"),
        pydantic.Field(alias="contactName", description="The contact's full name, not hashed."),
    ] = None
    """
    The contact's full name, not hashed.
    """

    contact_name_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contactNameHash"),
        pydantic.Field(
            alias="contactNameHash",
            description="The hash of contact's full name, generated using Fingerprint2011(). Cast this field to string in javascript to make it compile in js.",
        ),
    ] = None
    """
    The hash of contact's full name, generated using Fingerprint2011(). Cast this field to string in javascript to make it compile in js.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
