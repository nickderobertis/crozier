

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesSipProviderInfo(UniversalBaseModel):
    """
    Session Initiation Protocol (SIP) information for providers that use SIP to initiate multimedia communication sessions, like Google Voice and Fi. https://en.wikipedia.org/wiki/Session_Initiation_Protocol
    """

    provider_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerId"),
        pydantic.Field(
            alias="providerId",
            description="The providers id (MID) which is the primary identifier for a call provider within the Assistant. A MID, or machine identifier, is a unique identifier issued by Knowledge Graph for all entities contained in it's graph.",
        ),
    ] = None
    """
    The providers id (MID) which is the primary identifier for a call provider within the Assistant. A MID, or machine identifier, is a unique identifier issued by Knowledge Graph for all entities contained in it's graph.
    """

    realm: typing.Optional[str] = pydantic.Field(default=None)
    """
    Calling realm to be use for each call. i.e. For anonymous, this would be set to anonymous.chirp.google.com
    """

    use_birdsong_tacl: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useBirdsongTacl"),
        pydantic.Field(
            alias="useBirdsongTacl",
            description="If true, client should use the Birdsong TaCL API for this call. Uses the VoiceCallManager API by default. For more details: go/birdsong-migration-google-home",
        ),
    ] = None
    """
    If true, client should use the Birdsong TaCL API for this call. Uses the VoiceCallManager API by default. For more details: go/birdsong-migration-google-home
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
