

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TaskDump(UniversalBaseModel):
    archive_id: str = pydantic.Field()
    """
    Hex-encoded Hubris archive ID.
    """

    base64zip: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="base64_zip"),
        pydantic.Field(alias="base64_zip", description="Base64-encoded zip file containing dehydrated task dump."),
    ]
    """
    Base64-encoded zip file containing dehydrated task dump.
    """

    bord: str = pydantic.Field()
    """
    `BORD` field from the caboose.
    """

    gitc: str = pydantic.Field()
    """
    `GITC` field from the caboose.
    """

    task_index: int = pydantic.Field()
    """
    Index of the crashed task.
    """

    timestamp: int = pydantic.Field()
    """
    Hubris timestamp at which the task crash occurred.
    """

    vers: typing.Optional[str] = pydantic.Field(default=None)
    """
    `VERS` field from the caboose, if present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
