

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .sentence_boundary_annotations_instance import SentenceBoundaryAnnotationsInstance


class SentenceBoundaryAnnotations(UniversalBaseModel):
    """
    Sentence boundaries.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Used for application-specific information about the whole set of SentenceBoundaryAnnotations. Example: SAFT Team uses this to store an nlp_saft.Document proto giving any processing errors encountered.
    """

    instance: typing.Optional[typing.List[SentenceBoundaryAnnotationsInstance]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
