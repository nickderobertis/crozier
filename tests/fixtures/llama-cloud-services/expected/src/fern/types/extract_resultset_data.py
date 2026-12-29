

import typing

from .extract_resultset_data_one_item_value import ExtractResultsetDataOneItemValue
from .extract_resultset_data_zero_value import ExtractResultsetDataZeroValue

ExtractResultsetData = typing.Union[
    typing.Dict[str, typing.Optional[ExtractResultsetDataZeroValue]],
    typing.List[typing.Dict[str, typing.Optional[ExtractResultsetDataOneItemValue]]],
]
