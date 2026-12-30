

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class NlpSemanticParsingPersonalReferenceAnnotation(UniversalBaseModel):
    """
    A collection of any number of QRefAnnotations that designate a Copley Personal Reference and its Resolutions. This is used to handle personalized intents such as "navigate to my hotel" or "when is my mom's anniversary". See go/copley. This Annotation may contain only a reference with no resolutions for the failure case (go/copley-punts). TODO(bhorst) Rename this to remove the Copley codename.
    """

    reference: typing.Optional["NlpSemanticParsingQRefAnnotation"] = pydantic.Field(default=None)
    """
    A Copley Personal Reference represents a user's reference to a something that could be personal entity, e.g. "my hotel", "mom", "brunch".
    """

    resolutions: typing.Optional[typing.List["NlpSemanticParsingQRefAnnotation"]] = pydantic.Field(default=None)
    """
    A Copley Personal Resolution represents the resolution of a Reference, e.g. if the user has a reservation at The Kendall Hotel, the reference "my hotel" could be resolved to The Kendall Hotel, and there would be a QRefAnnotation containing the mid and other data. It is possible for there to be zero resolutions for a given reference.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_q_ref_annotation import NlpSemanticParsingQRefAnnotation

update_forward_refs(
    NlpSemanticParsingPersonalReferenceAnnotation, NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation
)
