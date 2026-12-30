

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .anchor_kind import AnchorKind
from .severity import Severity


class Thread(UniversalBaseModel):
    """
    A single anchored critique. `anchorId` is a bulletId / itemId / sectionId.
    """

    anchor_id: typing_extensions.Annotated[str, FieldMetadata(alias="anchorId"), pydantic.Field(alias="anchorId")]
    anchor_kind: typing_extensions.Annotated[
        typing.Optional[AnchorKind], FieldMetadata(alias="anchorKind"), pydantic.Field(alias="anchorKind")
    ] = None
    comment: str
    severity: Severity
    suggested_revision: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="suggestedRevision"), pydantic.Field(alias="suggestedRevision")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
