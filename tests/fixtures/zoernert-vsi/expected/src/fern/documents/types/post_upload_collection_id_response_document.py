

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostUploadCollectionIdResponseDocument(UniversalBaseModel):
    id: typing.Optional[int] = None
    filename: typing.Optional[str] = None
    file_type: typing.Optional[str] = None
    collection_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
