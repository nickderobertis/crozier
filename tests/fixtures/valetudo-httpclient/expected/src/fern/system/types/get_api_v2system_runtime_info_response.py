

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2SystemRuntimeInfoResponse(UniversalBaseModel):
    uptime: typing.Optional[float] = pydantic.Field(default=None)
    """
    The uptime of the currently running Valetudo process in seconds
    """

    argv: typing.Optional[typing.List[str]] = None
    exec_argv: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="execArgv"), pydantic.Field(alias="execArgv")
    ] = None
    exec_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="execPath"), pydantic.Field(alias="execPath")
    ] = None
    uid: typing.Optional[float] = pydantic.Field(default=None)
    """
    UID of the running Valetudo process
    """

    gid: typing.Optional[float] = pydantic.Field(default=None)
    """
    GID of the running Valetudo process
    """

    pid: typing.Optional[float] = pydantic.Field(default=None)
    """
    PID of the running Valetudo process
    """

    versions: typing.Optional[typing.Dict[str, typing.Any]] = None
    env: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
