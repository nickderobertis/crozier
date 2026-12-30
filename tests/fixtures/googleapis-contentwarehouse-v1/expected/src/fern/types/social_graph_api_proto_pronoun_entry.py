

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_pronoun_entry_pronoun_type import SocialGraphApiProtoPronounEntryPronounType


class SocialGraphApiProtoPronounEntry(UniversalBaseModel):
    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description="Locale option in which the pronouns were set, in the BCP-47 format. Set by the client at write time.",
        ),
    ] = None
    """
    Locale option in which the pronouns were set, in the BCP-47 format. Set by the client at write time.
    """

    pronoun_type: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPronounEntryPronounType],
        FieldMetadata(alias="pronounType"),
        pydantic.Field(
            alias="pronounType",
            description="The pronoun entry type that the user has selected. This indicates which locale-independent classification of pronoun was selected (or optionally, if it is a custom field).",
        ),
    ] = None
    """
    The pronoun entry type that the user has selected. This indicates which locale-independent classification of pronoun was selected (or optionally, if it is a custom field).
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's preferred pronouns. Eg. "they / them". This is a human-readable string to be displayed as the user's pronoun. Set at write-time, regardless of pronoun-type. Value is returned as it was set (no localization).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
