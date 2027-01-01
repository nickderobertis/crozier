

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProfileImportQuota(UniversalBaseModel):
    is_paid: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPaid"), pydantic.Field(alias="isPaid")
    ] = None
    remaining: typing.Optional[int] = None
    limit: typing.Optional[int] = None
    resets_in_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="resetsInSeconds"), pydantic.Field(alias="resetsInSeconds")
    ] = None
    connected_username: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="connectedUsername"),
        pydantic.Field(
            alias="connectedUsername",
            description="The GitHub login connected via OAuth, when known (GitHub quota only).",
        ),
    ] = None
    """
    The GitHub login connected via OAuth, when known (GitHub quota only).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
