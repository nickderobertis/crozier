

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserObjectCount(UniversalBaseModel):
    """
    Relational counts for the user's own records.
    """

    api_keys: typing_extensions.Annotated[int, FieldMetadata(alias="apiKeys"), pydantic.Field(alias="apiKeys")]
    share_links: typing_extensions.Annotated[int, FieldMetadata(alias="shareLinks"), pydantic.Field(alias="shareLinks")]
    resumes: int = pydantic.Field()
    """
    Counts every Document the user owns — every `type`, and soft-deleted ones included.
    It is not a count of RESUME-type documents. Use `GET /documents` for an accurate,
    filterable list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
