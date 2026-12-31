

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_mount_kind import PublicationMountKind


class PublicationMount(UniversalBaseModel):
    handle: str
    kind: PublicationMountKind = pydantic.Field()
    """
    New authoring uses object_store. The historical s3 value is a compatibility input normalized before a new revision is signed.
    """

    read_only: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Publication authoring defaults mounts to read-only.
    """

    binding: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provider-owned binding material. It must be omitted from a PublicationIntent; author-supplied values are rejected.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
