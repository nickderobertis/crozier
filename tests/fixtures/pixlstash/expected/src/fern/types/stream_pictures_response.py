

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .grid_picture import GridPicture


class StreamPicturesResponse(UniversalBaseModel):
    """
    One batch of the streaming listing plus pagination state.
    """

    pictures: typing.List[GridPicture] = pydantic.Field()
    """
    Pictures in this batch, in sort order.
    """

    done: bool = pydantic.Field()
    """
    True when the underlying SQL row count for this batch was <= batch_limit, i.e. there are no further rows to fetch.
    """

    next_offset: int = pydantic.Field()
    """
    Offset to pass on the next request to continue paginating.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
