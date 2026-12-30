

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDocumentaiV1DocumentPageDimension(UniversalBaseModel):
    """
    Dimension for the page.
    """

    height: typing.Optional[float] = pydantic.Field(default=None)
    """
    Page height.
    """

    unit: typing.Optional[str] = pydantic.Field(default=None)
    """
    Dimension unit.
    """

    width: typing.Optional[float] = pydantic.Field(default=None)
    """
    Page width.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
