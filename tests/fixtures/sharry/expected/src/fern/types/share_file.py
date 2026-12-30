

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ShareFile(UniversalBaseModel):
    """
    Details about a file belonging to a share.
    """

    id: str = pydantic.Field()
    """
    The identifier of that file.
    """

    filename: str = pydantic.Field()
    """
    An optional filename.
    """

    size: int = pydantic.Field()
    """
    The size of the file as advertised when the upload is
    initiated.
    """

    mimetype: str = pydantic.Field()
    """
    The mimetype as detected by Sharry.
    """

    checksum: str = pydantic.Field()
    """
    The (sha256) checksum of the file's contents. It might be
    empty if it hasn't been computed yet.
    """

    stored_size: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="storedSize"),
        pydantic.Field(
            alias="storedSize",
            description="This indicates the size of bytes that have really been\nwritten to the store. If this differs to the `size`\nproperty, then the file is only partially uploaded.",
        ),
    ]
    """
    This indicates the size of bytes that have really been
    written to the store. If this differs to the `size`
    property, then the file is only partially uploaded.
    """

    created: int = pydantic.Field()
    """
    When this file has been added to the share.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
