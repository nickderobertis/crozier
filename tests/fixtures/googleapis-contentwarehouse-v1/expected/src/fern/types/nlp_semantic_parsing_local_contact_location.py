

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_communication_phone_type import NlpSemanticParsingModelsCommunicationPhoneType
from .nlp_semantic_parsing_models_communication_recipient import NlpSemanticParsingModelsCommunicationRecipient


class NlpSemanticParsingLocalContactLocation(UniversalBaseModel):
    """
    Contact information for the |contact_location| field in LocationElement.
    """

    contact: typing.Optional[NlpSemanticParsingModelsCommunicationRecipient] = pydantic.Field(default=None)
    """
    Contact as a location.
    """

    contact_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsCommunicationPhoneType],
        FieldMetadata(alias="contactType"),
        pydantic.Field(alias="contactType", description="The type of contact address (home, work, etc)."),
    ] = None
    """
    The type of contact address (home, work, etc).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingLocalContactLocation)
