

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphWireProtoPeopleapiAffinityMetadataClientInteractionInfo(UniversalBaseModel):
    is_direct_client_interaction: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDirectClientInteraction"),
        pydantic.Field(
            alias="isDirectClientInteraction",
            description="Whether this suggestion is an edge directly from the client. E.g., a suggestion with which the user shared a photo on photos app.",
        ),
    ] = None
    """
    Whether this suggestion is an edge directly from the client. E.g., a suggestion with which the user shared a photo on photos app.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
