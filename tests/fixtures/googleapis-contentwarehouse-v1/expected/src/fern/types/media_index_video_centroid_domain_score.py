

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MediaIndexVideoCentroidDomainScore(UniversalBaseModel):
    """
    See go/video-centroid-domain-score.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The domain this score was generated for.
    """

    num_docs: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numDocs"),
        pydantic.Field(
            alias="numDocs", description="Number of pages from the domain used to generate this DomainScore."
        ),
    ] = None
    """
    Number of pages from the domain used to generate this DomainScore.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    In general, lower scores indicate the video is appearing on more diverse pages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
