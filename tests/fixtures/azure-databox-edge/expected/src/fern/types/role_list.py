

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .role import Role


class RoleList(UniversalBaseModel):
    """
    Collection of all the roles on the Data Box Edge device.
    """

    next_link: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextLink"),
        pydantic.Field(alias="nextLink", description="Link to the next set of results."),
    ] = None
    """
    Link to the next set of results.
    """

    value: typing.Optional[typing.List[Role]] = pydantic.Field(default=None)
    """
    The Value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
