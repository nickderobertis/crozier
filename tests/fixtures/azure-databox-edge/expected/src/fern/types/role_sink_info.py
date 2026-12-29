

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RoleSinkInfo(UniversalBaseModel):
    """
    Compute role against which events will be raised.
    """

    role_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="roleId"), pydantic.Field(alias="roleId", description="Compute role ID.")
    ]
    """
    Compute role ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
