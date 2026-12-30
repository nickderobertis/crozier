

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VideoAssetsVenomAcl(UniversalBaseModel):
    """
    Valid fields in ACL are "mdb/groupname", or "user/username", e.g., "mdb/youtube-prod", or "user/alice".
    """

    owner: typing.Optional[str] = pydantic.Field(default=None)
    """
    REQUIRED: the current owner of this video. Please note that owner does not get implicit reader/writer access. You must set them explicitly.
    """

    reader: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Allowed readers of this video.
    """

    writer: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Allowed writers of this video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
