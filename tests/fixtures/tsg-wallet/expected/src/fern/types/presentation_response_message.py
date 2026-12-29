

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .presentation_response_message_presentation_item import PresentationResponseMessagePresentationItem
from .presentation_submission import PresentationSubmission


class PresentationResponseMessage(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ]
    type: str
    presentation: typing.List[PresentationResponseMessagePresentationItem]
    presentation_submission: typing_extensions.Annotated[
        typing.Optional[PresentationSubmission],
        FieldMetadata(alias="presentationSubmission"),
        pydantic.Field(alias="presentationSubmission"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(PresentationResponseMessage)
