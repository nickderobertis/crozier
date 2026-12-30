

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReadAuthMethodResponseData(UniversalBaseModel):
    accessor: typing.Optional[str] = None
    external_entropy_access: typing.Optional[bool] = None
    local: typing.Optional[bool] = None
    config: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Configuration for this mount, such as `plugin_name`.
    """

    options: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The options to pass into the backend
    """

    seal_wrap: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to turn on seal wrapping for the mount.
    """

    description: typing.Optional[str] = None
    type: str = pydantic.Field()
    """
    The type of the backend. Example: "userpass"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
