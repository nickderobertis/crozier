

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.root_model_list_prompt_template import RootModelListPromptTemplate
from .raw_client import AsyncRawPromptTemplateClient, RawPromptTemplateClient


class PromptTemplateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPromptTemplateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPromptTemplateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPromptTemplateClient
        """
        return self._raw_client

    def get_all_prompt_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RootModelListPromptTemplate:
        """
        Retrieve all prompt templates from the database.

        Args:
            prompt_template_service (PromptTemplateService): The service responsible for retrieving prompt templates.

        Returns:
            PromptTemplatesResponseModel: A model representing all prompt templates.

        Raises:
            HTTPException: An error with status code 404 if no prompt templates are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RootModelListPromptTemplate
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.prompt_template.get_all_prompt_templates()
        """
        _response = self._raw_client.get_all_prompt_templates(request_options=request_options)
        return _response.data

    def get_all_prompt_templates_names(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Retrieve the names of all prompt templates from the database.

        Args:
            prompt_template_service (PromptTemplateService): The service responsible for retrieving prompt template names.

        Returns:
            list[str]: A list of prompt template names.

        Raises:
            HTTPException: An error with status code 404 if no prompt template names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.prompt_template.get_all_prompt_templates_names()
        """
        _response = self._raw_client.get_all_prompt_templates_names(request_options=request_options)
        return _response.data

    def delete_prompt_template(
        self, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Delete a prompt template from the database by its name.

        Args:
            prompt_template_name (str): The name of the prompt template to delete.
            prompt_template_service (PromptTemplateService): The service responsible for deleting the prompt template.

        Returns:
            dict[str, bool]: A dictionary with a key 'success' indicating the result of the deletion operation.

        Raises:
            HTTPException: An error with status code 404 if the prompt template is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        prompt_template_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.prompt_template.delete_prompt_template(
            prompt_template_name="prompt_template_name",
        )
        """
        _response = self._raw_client.delete_prompt_template(prompt_template_name, request_options=request_options)
        return _response.data


class AsyncPromptTemplateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPromptTemplateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPromptTemplateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPromptTemplateClient
        """
        return self._raw_client

    async def get_all_prompt_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RootModelListPromptTemplate:
        """
        Retrieve all prompt templates from the database.

        Args:
            prompt_template_service (PromptTemplateService): The service responsible for retrieving prompt templates.

        Returns:
            PromptTemplatesResponseModel: A model representing all prompt templates.

        Raises:
            HTTPException: An error with status code 404 if no prompt templates are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RootModelListPromptTemplate
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.prompt_template.get_all_prompt_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_prompt_templates(request_options=request_options)
        return _response.data

    async def get_all_prompt_templates_names(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Retrieve the names of all prompt templates from the database.

        Args:
            prompt_template_service (PromptTemplateService): The service responsible for retrieving prompt template names.

        Returns:
            list[str]: A list of prompt template names.

        Raises:
            HTTPException: An error with status code 404 if no prompt template names are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.prompt_template.get_all_prompt_templates_names()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_prompt_templates_names(request_options=request_options)
        return _response.data

    async def delete_prompt_template(
        self, prompt_template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, bool]:
        """
        Delete a prompt template from the database by its name.

        Args:
            prompt_template_name (str): The name of the prompt template to delete.
            prompt_template_service (PromptTemplateService): The service responsible for deleting the prompt template.

        Returns:
            dict[str, bool]: A dictionary with a key 'success' indicating the result of the deletion operation.

        Raises:
            HTTPException: An error with status code 404 if the prompt template is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        prompt_template_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, bool]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.prompt_template.delete_prompt_template(
                prompt_template_name="prompt_template_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_prompt_template(prompt_template_name, request_options=request_options)
        return _response.data
