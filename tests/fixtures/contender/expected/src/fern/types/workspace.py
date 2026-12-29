

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Workspace(UniversalBaseModel):
    """
    One isolated tenant. `ownerEmail` is the account that created it; rows scope to `id`.
    """

    id: str
    name: str
    owner_email: typing_extensions.Annotated[str, FieldMetadata(alias="ownerEmail"), pydantic.Field(alias="ownerEmail")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
