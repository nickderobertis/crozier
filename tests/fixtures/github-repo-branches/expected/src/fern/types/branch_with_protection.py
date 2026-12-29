

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .branch_protection import BranchProtection
from .branch_with_protection_links import BranchWithProtectionLinks
from .commit import Commit


class BranchWithProtection(UniversalBaseModel):
    """
    Branch With Protection
    """

    name: str
    commit: Commit
    links: typing_extensions.Annotated[
        BranchWithProtectionLinks, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ]
    protected: bool
    protection: BranchProtection
    protection_url: str
    pattern: typing.Optional[str] = None
    required_approving_review_count: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
