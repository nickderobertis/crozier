

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WorkspaceLimitResponse(UniversalBaseModel):
    can_create: typing_extensions.Annotated[bool, FieldMetadata(alias="canCreate"), pydantic.Field(alias="canCreate")]
    current_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="currentCount"), pydantic.Field(alias="currentCount")
    ]
    limit: int
    remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    Remaining free workspace creations, or null for unlimited internal Tuturuuu accounts.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
