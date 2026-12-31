

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.custom_field_v2 import CustomFieldV2
from ..types.custom_value_v2 import CustomValueV2
from .raw_client import AsyncRawCustomFieldsV2Client, RawCustomFieldsV2Client
from .types.post_v2custom_fields_fields_request_choice_options_item import (
    PostV2CustomFieldsFieldsRequestChoiceOptionsItem,
)
from .types.post_v2custom_fields_fields_request_editable import PostV2CustomFieldsFieldsRequestEditable
from .types.post_v2custom_fields_fields_request_field_type import PostV2CustomFieldsFieldsRequestFieldType
from .types.post_v2custom_fields_fields_request_visible import PostV2CustomFieldsFieldsRequestVisible


OMIT = typing.cast(typing.Any, ...)


class CustomFieldsV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCustomFieldsV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCustomFieldsV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCustomFieldsV2Client
        """
        return self._raw_client

    def get_custom_fields(
        self,
        *,
        id: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        slug_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CustomFieldV2]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field by its id. For example `T-shirt size` identifier is 4. you can search the custom field by the id 4.
         - label: you can query a field by its label for example `T shirt size`
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter fields that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields by its id instead of its name.

        Parameters
        ----------
        id : typing.Optional[int]

        label : typing.Optional[str]

        slug_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomFieldV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.custom_fields_v2.get_custom_fields(
            label="tshirt size",
            slug_name="employees-questions",
        )
        """
        _response = self._raw_client.get_custom_fields(
            id=id, label=label, slug_id=slug_id, slug_name=slug_name, request_options=request_options
        )
        return _response.data

    def create_a_custom_field(
        self,
        *,
        label: str,
        slug_name: str,
        field_type: PostV2CustomFieldsFieldsRequestFieldType,
        required: bool,
        editable: PostV2CustomFieldsFieldsRequestEditable,
        visible: PostV2CustomFieldsFieldsRequestVisible,
        min_value: typing.Optional[int] = OMIT,
        max_value: typing.Optional[int] = OMIT,
        choice_options: typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomFieldV2:
        """
        This endpoint allows you to create custom fields you must provide these parameters
        - label: custom field visible name for example `T shirt size` - slug_name: the resource that you want to save the custom field, for example to save `t-shirt size` field in employee you must use `employees-questions` value - field_type: the kind of field value you want to store: text (input), long text (text area), number (input number) or single choice (select input) - required: You can set if the field is mandatory - visible: You can set the roles can see the field (own, reportees, team leader or everybody) - editable: You can set the roles can edit the field (own, reportees, team leader or everybody) - choice_options: You can provide an array of choices to set the options of a single choice field

        Parameters
        ----------
        label : str

        slug_name : str

        field_type : PostV2CustomFieldsFieldsRequestFieldType

        required : bool

        editable : PostV2CustomFieldsFieldsRequestEditable

        visible : PostV2CustomFieldsFieldsRequestVisible

        min_value : typing.Optional[int]

        max_value : typing.Optional[int]

        choice_options : typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomFieldV2
            OK

        Examples
        --------
        from fern.custom_fields_v2 import (
            PostV2CustomFieldsFieldsRequestEditable,
            PostV2CustomFieldsFieldsRequestFieldType,
            PostV2CustomFieldsFieldsRequestVisible,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.custom_fields_v2.create_a_custom_field(
            label="t shirt",
            slug_name="employees-questions",
            field_type=PostV2CustomFieldsFieldsRequestFieldType.TEXT,
            required=True,
            editable=PostV2CustomFieldsFieldsRequestEditable.OWNED,
            visible=PostV2CustomFieldsFieldsRequestVisible.OWNED,
        )
        """
        _response = self._raw_client.create_a_custom_field(
            label=label,
            slug_name=slug_name,
            field_type=field_type,
            required=required,
            editable=editable,
            visible=visible,
            min_value=min_value,
            max_value=max_value,
            choice_options=choice_options,
            request_options=request_options,
        )
        return _response.data

    def delete_a_custom_field(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomFieldV2]:
        """
        Delete a custom field by its id

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomFieldV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.custom_fields_v2.delete_a_custom_field(
            id=1,
        )
        """
        _response = self._raw_client.delete_a_custom_field(id, request_options=request_options)
        return _response.data

    def get_custom_field_values(
        self,
        *,
        id: typing.Optional[int] = None,
        slug_id: typing.Optional[int] = None,
        field_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        field_value: typing.Optional[str] = None,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CustomValueV2]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field value by its id. For example identity card value `12345678Z` identifier is 4. you can search the custom field by the id 4.
         - value: You can query a field by value. For example an employee have a custom field which is "Computer" and it's value is "PC" you can search it by this value.
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter custom field values that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields values by its slug id instead of its slug name.
         - field_id: You can use the available field id to filter custom field values that belong to this field.
         - employee_ids: You can use the available employee ids to filter custom field values that belong to these employees.

        Parameters
        ----------
        id : typing.Optional[int]

        slug_id : typing.Optional[int]

        field_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        field_value : typing.Optional[str]

        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomValueV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.custom_fields_v2.get_custom_field_values(
            slug_name="employees-questions",
            field_value="red",
        )
        """
        _response = self._raw_client.get_custom_field_values(
            id=id,
            slug_id=slug_id,
            field_id=field_id,
            slug_name=slug_name,
            field_value=field_value,
            employee_ids=employee_ids,
            request_options=request_options,
        )
        return _response.data

    def update_custom_field_value(
        self, id: int, *, value: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomFieldV2:
        """
        This endpoint allows you to update custom fields values

        Parameters
        ----------
        id : int
            (Required)

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomFieldV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.custom_fields_v2.update_custom_field_value(
            id=1,
        )
        """
        _response = self._raw_client.update_custom_field_value(id, value=value, request_options=request_options)
        return _response.data


class AsyncCustomFieldsV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCustomFieldsV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCustomFieldsV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCustomFieldsV2Client
        """
        return self._raw_client

    async def get_custom_fields(
        self,
        *,
        id: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        slug_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CustomFieldV2]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field by its id. For example `T-shirt size` identifier is 4. you can search the custom field by the id 4.
         - label: you can query a field by its label for example `T shirt size`
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter fields that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields by its id instead of its name.

        Parameters
        ----------
        id : typing.Optional[int]

        label : typing.Optional[str]

        slug_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomFieldV2]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.custom_fields_v2.get_custom_fields(
                label="tshirt size",
                slug_name="employees-questions",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_fields(
            id=id, label=label, slug_id=slug_id, slug_name=slug_name, request_options=request_options
        )
        return _response.data

    async def create_a_custom_field(
        self,
        *,
        label: str,
        slug_name: str,
        field_type: PostV2CustomFieldsFieldsRequestFieldType,
        required: bool,
        editable: PostV2CustomFieldsFieldsRequestEditable,
        visible: PostV2CustomFieldsFieldsRequestVisible,
        min_value: typing.Optional[int] = OMIT,
        max_value: typing.Optional[int] = OMIT,
        choice_options: typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomFieldV2:
        """
        This endpoint allows you to create custom fields you must provide these parameters
        - label: custom field visible name for example `T shirt size` - slug_name: the resource that you want to save the custom field, for example to save `t-shirt size` field in employee you must use `employees-questions` value - field_type: the kind of field value you want to store: text (input), long text (text area), number (input number) or single choice (select input) - required: You can set if the field is mandatory - visible: You can set the roles can see the field (own, reportees, team leader or everybody) - editable: You can set the roles can edit the field (own, reportees, team leader or everybody) - choice_options: You can provide an array of choices to set the options of a single choice field

        Parameters
        ----------
        label : str

        slug_name : str

        field_type : PostV2CustomFieldsFieldsRequestFieldType

        required : bool

        editable : PostV2CustomFieldsFieldsRequestEditable

        visible : PostV2CustomFieldsFieldsRequestVisible

        min_value : typing.Optional[int]

        max_value : typing.Optional[int]

        choice_options : typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomFieldV2
            OK

        Examples
        --------
        import asyncio

        from fern.custom_fields_v2 import (
            PostV2CustomFieldsFieldsRequestEditable,
            PostV2CustomFieldsFieldsRequestFieldType,
            PostV2CustomFieldsFieldsRequestVisible,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.custom_fields_v2.create_a_custom_field(
                label="t shirt",
                slug_name="employees-questions",
                field_type=PostV2CustomFieldsFieldsRequestFieldType.TEXT,
                required=True,
                editable=PostV2CustomFieldsFieldsRequestEditable.OWNED,
                visible=PostV2CustomFieldsFieldsRequestVisible.OWNED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_custom_field(
            label=label,
            slug_name=slug_name,
            field_type=field_type,
            required=required,
            editable=editable,
            visible=visible,
            min_value=min_value,
            max_value=max_value,
            choice_options=choice_options,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_custom_field(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomFieldV2]:
        """
        Delete a custom field by its id

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomFieldV2]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.custom_fields_v2.delete_a_custom_field(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_custom_field(id, request_options=request_options)
        return _response.data

    async def get_custom_field_values(
        self,
        *,
        id: typing.Optional[int] = None,
        slug_id: typing.Optional[int] = None,
        field_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        field_value: typing.Optional[str] = None,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CustomValueV2]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field value by its id. For example identity card value `12345678Z` identifier is 4. you can search the custom field by the id 4.
         - value: You can query a field by value. For example an employee have a custom field which is "Computer" and it's value is "PC" you can search it by this value.
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter custom field values that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields values by its slug id instead of its slug name.
         - field_id: You can use the available field id to filter custom field values that belong to this field.
         - employee_ids: You can use the available employee ids to filter custom field values that belong to these employees.

        Parameters
        ----------
        id : typing.Optional[int]

        slug_id : typing.Optional[int]

        field_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        field_value : typing.Optional[str]

        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomValueV2]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.custom_fields_v2.get_custom_field_values(
                slug_name="employees-questions",
                field_value="red",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_field_values(
            id=id,
            slug_id=slug_id,
            field_id=field_id,
            slug_name=slug_name,
            field_value=field_value,
            employee_ids=employee_ids,
            request_options=request_options,
        )
        return _response.data

    async def update_custom_field_value(
        self, id: int, *, value: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomFieldV2:
        """
        This endpoint allows you to update custom fields values

        Parameters
        ----------
        id : int
            (Required)

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomFieldV2
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.custom_fields_v2.update_custom_field_value(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_custom_field_value(id, value=value, request_options=request_options)
        return _response.data
