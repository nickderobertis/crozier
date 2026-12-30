

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .anchor_kind import AnchorKind
from .fact_verdict import FactVerdict
from .severity import Severity


class FactCheckThread(UniversalBaseModel):
    anchor_id: typing_extensions.Annotated[str, FieldMetadata(alias="anchorId"), pydantic.Field(alias="anchorId")]
    anchor_kind: typing_extensions.Annotated[
        typing.Optional[AnchorKind], FieldMetadata(alias="anchorKind"), pydantic.Field(alias="anchorKind")
    ] = None
    claim: str
    comment: str
    severity: Severity
    source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")
    ] = None
    suggested_revision: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="suggestedRevision"), pydantic.Field(alias="suggestedRevision")
    ] = None
    verdict: FactVerdict

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
