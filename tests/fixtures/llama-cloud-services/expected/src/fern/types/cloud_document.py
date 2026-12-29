

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CloudDocument(UniversalBaseModel):
    """
    Cloud document stored in S3.
    """

    text: str
    metadata: typing.Dict[str, typing.Any]
    excluded_embed_metadata_keys: typing.Optional[typing.List[str]] = None
    excluded_llm_metadata_keys: typing.Optional[typing.List[str]] = None
    page_positions: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    indices in the CloudDocument.text where a new page begins. e.g. Second page starts at index specified by page_positions[1].
    """

    id: str
    status_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
