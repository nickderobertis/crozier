

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DocumentAncestor(UniversalBaseModel):
    """
    An object representing related documents to another document.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier of the related document.
    """

    invoice_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Invoice number of the related document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
