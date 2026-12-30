

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LogsSemanticInterpretationIntentQuerySupportTransferRule(UniversalBaseModel):
    """
    Logs version of the repository_webref.SupportTransferRule proto Non-logs version supports go/stbr
    """

    allow_wildcard_intents: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowWildcardIntents"), pydantic.Field(alias="allowWildcardIntents")
    ] = None
    domain: typing.Optional[str] = None
    is_reverse_link: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isReverseLink"), pydantic.Field(alias="isReverseLink")
    ] = None
    mentions_only: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="mentionsOnly"), pydantic.Field(alias="mentionsOnly")
    ] = None
    support_share: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="supportShare"), pydantic.Field(alias="supportShare")
    ] = None
    target_collection: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="targetCollection"), pydantic.Field(alias="targetCollection")
    ] = None
    user_country: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userCountry"), pydantic.Field(alias="userCountry")
    ] = None
    user_language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userLanguage"), pydantic.Field(alias="userLanguage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
