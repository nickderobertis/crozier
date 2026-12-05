

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vector_store_file_object_last_error_code import VectorStoreFileObjectLastErrorCode


class VectorStoreFileObjectLastError(UniversalBaseModel):
    """
    The last error associated with this vector store file. Will be `null` if there are no errors.
    """

    code: VectorStoreFileObjectLastErrorCode = pydantic.Field()
    """
    One of `server_error` or `rate_limit_exceeded`.
    """

    message: str = pydantic.Field()
    """
    A human-readable description of the error.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
