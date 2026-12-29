

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApplyConflict(UniversalBaseModel):
    """
    A proposal `apply` skipped (e.g. a stale enrich target in PR-E, or a malformed unit) so the
    rest of the accepted set still lands — apply is partial, never all-or-nothing.
    """

    proposal_id: typing_extensions.Annotated[str, FieldMetadata(alias="proposalId"), pydantic.Field(alias="proposalId")]
    reason: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
