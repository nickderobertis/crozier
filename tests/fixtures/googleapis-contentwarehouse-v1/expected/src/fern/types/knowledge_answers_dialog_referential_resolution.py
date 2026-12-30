

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_dialog_referential_resolution_resolution_type import (
    KnowledgeAnswersDialogReferentialResolutionResolutionType,
)


class KnowledgeAnswersDialogReferentialResolution(UniversalBaseModel):
    """
    How a piece of data was resolved through external data (either elsewhere in the query, or from a previous query). Examples: [obama and his age] -> "his" is resolved from the Obama entity obama -> "he" is resolved from the Obama entity starbucks -> Q2 is resolved from the list of shops
    """

    refers_to_full_mrf: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="refersToFullMrf"),
        pydantic.Field(
            alias="refersToFullMrf",
            description="True iff this ReferentialResolution is part of an intent and refers to the full MRF subtree (rather than just the intent).",
        ),
    ] = None
    """
    True iff this ReferentialResolution is part of an intent and refers to the full MRF subtree (rather than just the intent).
    """

    resolution_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersDialogReferentialResolutionResolutionType],
        FieldMetadata(alias="resolutionType"),
        pydantic.Field(alias="resolutionType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
