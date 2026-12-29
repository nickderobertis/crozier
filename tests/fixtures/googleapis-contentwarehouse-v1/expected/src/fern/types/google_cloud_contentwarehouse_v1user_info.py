

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1UserInfo(UniversalBaseModel):
    """
    The user information.
    """

    group_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="groupIds"),
        pydantic.Field(
            alias="groupIds",
            description='The unique group identifications which the user is belong to. The format is "group:yyyy@example.com";',
        ),
    ] = None
    """
    The unique group identifications which the user is belong to. The format is "group:yyyy@example.com";
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique user identification string, as determined by the client. The maximum number of allowed characters is 255. Allowed characters include numbers 0 to 9, uppercase and lowercase letters, and restricted special symbols (:, @, +, -, _, ~) The format is "user:xxxx@example.com";
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
