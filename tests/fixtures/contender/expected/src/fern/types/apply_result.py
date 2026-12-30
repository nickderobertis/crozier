

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apply_conflict import ApplyConflict
from .master_profile import MasterProfile


class ApplyResult(UniversalBaseModel):
    """
    Result of applying the accepted proposals: how many landed, what was skipped, and the master
    as persisted.
    """

    applied_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="appliedCount"), pydantic.Field(alias="appliedCount")
    ]
    conflicts: typing.Optional[typing.List[ApplyConflict]] = None
    master: MasterProfile

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
