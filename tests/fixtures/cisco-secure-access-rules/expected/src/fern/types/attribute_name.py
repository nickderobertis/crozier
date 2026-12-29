

import typing

from .attribute_name_destination import AttributeNameDestination
from .attribute_name_destination_composite import AttributeNameDestinationComposite
from .attribute_name_source import AttributeNameSource
from .attribute_name_source_composite import AttributeNameSourceComposite

AttributeName = typing.Union[
    AttributeNameSource, AttributeNameSourceComposite, AttributeNameDestination, AttributeNameDestinationComposite
]
