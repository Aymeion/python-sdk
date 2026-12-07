from .api_util import (
    request_wrapper,
    request_looper,
    request_wrapper_async,
    request_looper_async,
    list_join,
)


class Custom:

    @staticmethod
    def get_custom_endpoint(endpoint, params = {}):
        """
        Call a GET custom endpoint.

        :param endpoint: A publisher uuid.
        :param params: Optional path parameters formatted as a dict.
        :return: JSON response or an empty dictionary.
        """
        result = request_looper(endpoint, params=params)
        return result if result is not None else {}
    
    @staticmethod
    def post_custom_endpoint(endpoint, params = {}, body = {}):
        """
        Call a POST custom endpoint.

        :param endpoint: A publisher uuid.
        :param params: Optional path parameters formatted as a dict.
        :param body: Optional body formatted as a dict.
        :return: JSON response or an empty dictionary.
        """
        result = request_looper(endpoint, params=params, body=body, method = "POST")
        return result if result is not None else {}


class CustomAsync:

    @staticmethod
    async def get_custom_endpoint(endpoint, params = {}):
        """
        Call a GET custom endpoint.

        :param endpoint: A publisher uuid.
        :param params: Optional path parameters formatted as a dict.
        :return: JSON response or an empty dictionary.
        """
        result = await request_looper_async(endpoint, params=params)
        return result if result is not None else {}
    
    @staticmethod
    async def post_custom_endpoint(endpoint, params = {}, body = {}):
        """
        Call a POST custom endpoint.

        :param endpoint: A publisher uuid.
        :param params: Optional path parameters formatted as a dict.
        :param body: Optional body formatted as a dict.
        :return: JSON response or an empty dictionary.
        """
        result = await request_looper_async(endpoint, params=params, body=body, method = "POST")
        return result if result is not None else {}
