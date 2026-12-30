

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQuerySupportTransferSignals(UniversalBaseModel):
    """
    Signals indicating whether this entity received or transferred support (and from which entities).
    """

    support_transfer_source: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supportTransferSource"),
        pydantic.Field(
            alias="supportTransferSource", description="Entities that transferred support to this entity (mids)."
        ),
    ] = None
    """
    Entities that transferred support to this entity (mids).
    """

    support_transfer_target: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supportTransferTarget"),
        pydantic.Field(
            alias="supportTransferTarget", description="Entities that received support from this entity (mids)."
        ),
    ] = None
    """
    Entities that received support from this entity (mids).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
