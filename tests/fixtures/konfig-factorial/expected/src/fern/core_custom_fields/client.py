

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.custom_field import CustomField
from ..types.custom_value import CustomValue
from .raw_client import AsyncRawCoreCustomFieldsClient, RawCoreCustomFieldsClient


OMIT = typing.cast(typing.Any, ...)


class CoreCustomFieldsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreCustomFieldsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreCustomFieldsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreCustomFieldsClient
        """
        return self._raw_client

    def get_custom_fields(
        self, *, field_group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomField]:
        """
        This endpoint allows you to fetch a collection of custom fields. The fields you receive in the response are governed by the `field_group` you supply in the body of your request.
        For now, there are 2 acceptable field groups:

         - `employees-questions` which refers to fields relating to an employee

         - `time-tracking-projects` which refers to fields relating to time tracking data

         - `contract-versions` which refers to fields relating to employee contract versions

        Parameters
        ----------
        field_group : str
            Available options: employees-questions (Employee's fields) time-tracking-projects (Shift's project)' contract-versions (Contract versions)'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomField]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_fields.get_custom_fields(
            field_group="employees-questions",
        )
        """
        _response = self._raw_client.get_custom_fields(field_group=field_group, request_options=request_options)
        return _response.data

    def given_a_custom_field_get_the_value_for_a_specific_instance(
        self, *, field_id: int, instance_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomValue:
        """
        Given a custom field, get the value for a specific instance

        Parameters
        ----------
        field_id : int
            Field Id

        instance_id : int
            Id of the model instance associated to the field

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomValue
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_fields.given_a_custom_field_get_the_value_for_a_specific_instance(
            field_id=1,
            instance_id=1,
        )
        """
        _response = self._raw_client.given_a_custom_field_get_the_value_for_a_specific_instance(
            field_id=field_id, instance_id=instance_id, request_options=request_options
        )
        return _response.data

    def create_a_value_for_a_custom_field(
        self, *, field_id: int, instance_id: int, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomValue:
        """
        As described, a `Custom Field Value` can be thought of as an answer/response to a `Custom Field` these answers/responses belong to the entity that inputed the values e.g. an employee who answered the t-shirt size question by filling it out in their factorial dashboard.
        This endpoint allows you to create values for custom fields. It requires an `instance_id` which refers to the `id` of the entity that owns this `Custom Value` e.g. an Employee for which the `employee_id` will correspond to the `instance_id`. It also requires a `field_id` to reference the `Custom Field` which this value is related to.
        You can think of `Custom Fields` and `Custom Values` as questions and answers.

        Parameters
        ----------
        field_id : int
            The id of the field this value belongs to

        instance_id : int
            The id of the entity that 'created' this value e.g. an employee who fills out the answer to a question

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomValue
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_fields.create_a_value_for_a_custom_field(
            field_id=1,
            instance_id=1,
            value="somelinktomyportfolio.com",
        )
        """
        _response = self._raw_client.create_a_value_for_a_custom_field(
            field_id=field_id, instance_id=instance_id, value=value, request_options=request_options
        )
        return _response.data


class AsyncCoreCustomFieldsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreCustomFieldsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreCustomFieldsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreCustomFieldsClient
        """
        return self._raw_client

    async def get_custom_fields(
        self, *, field_group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomField]:
        """
        This endpoint allows you to fetch a collection of custom fields. The fields you receive in the response are governed by the `field_group` you supply in the body of your request.
        For now, there are 2 acceptable field groups:

         - `employees-questions` which refers to fields relating to an employee

         - `time-tracking-projects` which refers to fields relating to time tracking data

         - `contract-versions` which refers to fields relating to employee contract versions

        Parameters
        ----------
        field_group : str
            Available options: employees-questions (Employee's fields) time-tracking-projects (Shift's project)' contract-versions (Contract versions)'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomField]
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
            await client.core_custom_fields.get_custom_fields(
                field_group="employees-questions",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_fields(field_group=field_group, request_options=request_options)
        return _response.data

    async def given_a_custom_field_get_the_value_for_a_specific_instance(
        self, *, field_id: int, instance_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomValue:
        """
        Given a custom field, get the value for a specific instance

        Parameters
        ----------
        field_id : int
            Field Id

        instance_id : int
            Id of the model instance associated to the field

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomValue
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
            await client.core_custom_fields.given_a_custom_field_get_the_value_for_a_specific_instance(
                field_id=1,
                instance_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.given_a_custom_field_get_the_value_for_a_specific_instance(
            field_id=field_id, instance_id=instance_id, request_options=request_options
        )
        return _response.data

    async def create_a_value_for_a_custom_field(
        self, *, field_id: int, instance_id: int, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomValue:
        """
        As described, a `Custom Field Value` can be thought of as an answer/response to a `Custom Field` these answers/responses belong to the entity that inputed the values e.g. an employee who answered the t-shirt size question by filling it out in their factorial dashboard.
        This endpoint allows you to create values for custom fields. It requires an `instance_id` which refers to the `id` of the entity that owns this `Custom Value` e.g. an Employee for which the `employee_id` will correspond to the `instance_id`. It also requires a `field_id` to reference the `Custom Field` which this value is related to.
        You can think of `Custom Fields` and `Custom Values` as questions and answers.

        Parameters
        ----------
        field_id : int
            The id of the field this value belongs to

        instance_id : int
            The id of the entity that 'created' this value e.g. an employee who fills out the answer to a question

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomValue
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
            await client.core_custom_fields.create_a_value_for_a_custom_field(
                field_id=1,
                instance_id=1,
                value="somelinktomyportfolio.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_value_for_a_custom_field(
            field_id=field_id, instance_id=instance_id, value=value, request_options=request_options
        )
        return _response.data
