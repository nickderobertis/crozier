

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .peoplestack_flexorgs_proto_internal_external import PeoplestackFlexorgsProtoInternalExternal


class AppsPeopleOzExternalMergedpeopleapiEmailExtendedData(UniversalBaseModel):
    """
    Extension data for a person email.
    """

    internal_external: typing_extensions.Annotated[
        typing.Optional[PeoplestackFlexorgsProtoInternalExternal],
        FieldMetadata(alias="internalExternal"),
        pydantic.Field(
            alias="internalExternal",
            description="For use with the CUSTOMER_INFO_ADDITIONAL_DATA extension. This includes information on whether the given email is internal to or external to the requesting user's domain.",
        ),
    ] = None
    """
    For use with the CUSTOMER_INFO_ADDITIONAL_DATA extension. This includes information on whether the given email is internal to or external to the requesting user's domain.
    """

    is_placeholder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPlaceholder"),
        pydantic.Field(
            alias="isPlaceholder",
            description="For ListPeoplebyKnownId to indicate an email is sythesized from a lookup email.",
        ),
    ] = None
    """
    For ListPeoplebyKnownId to indicate an email is sythesized from a lookup email.
    """

    smtp_server_supports_tls: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="smtpServerSupportsTls"),
        pydantic.Field(
            alias="smtpServerSupportsTls",
            description="For use with the TLS extension. Whether the SMTP server that handles delivery for this email address supports TLS encryption.",
        ),
    ] = None
    """
    For use with the TLS extension. Whether the SMTP server that handles delivery for this email address supports TLS encryption.
    """

    uses_confusing_characters: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usesConfusingCharacters"),
        pydantic.Field(
            alias="usesConfusingCharacters",
            description="For use with the Gmail Homograph Warning extension. Whether the email contains mixed character sets that could be used to decieve users. This field is populated by the GMAIL_SECURITY_DATA extension.",
        ),
    ] = None
    """
    For use with the Gmail Homograph Warning extension. Whether the email contains mixed character sets that could be used to decieve users. This field is populated by the GMAIL_SECURITY_DATA extension.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
