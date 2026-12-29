

import typing

from .attribute_value_array_integers import AttributeValueArrayIntegers
from .attribute_value_array_strings import AttributeValueArrayStrings

AttributeValue = typing.Union[str, bool, AttributeValueArrayIntegers, AttributeValueArrayStrings]
