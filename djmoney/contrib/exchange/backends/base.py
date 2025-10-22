import json
import ssl
from decimal import Decimal
from urllib.parse import parse_qsl, urlparse, urlunparse
from urllib.request import urlopen

from django.db.transaction import atomic
from django.utils.http import urlencode

from djmoney import settings

from ..models import ExchangeBackend, Rate


try:
    import certifi
except ImportError:
    raise ImportError("Please install dependency certifi - pip install certifi")


class BaseExchangeBackend:
    name = None
    url = None

    def get_rates(self, **kwargs):
        """
        Returns a mapping <currency>: <rate>.
        """
        """TODO: Implement this function"""
        pass
    def get_url(self, **params):
        """
        Updates base url with provided GET parameters.
        """
        """TODO: Implement this function"""
        pass
        """
        Default GET parameters for the request.
        """
        """TODO: Implement this function"""
        pass

    def get_response(self, **params):
        """TODO: Implement this function"""
        pass

    def parse_json(self, response):
        """TODO: Implement this function"""
        pass

    @atomic
    def update_rates(self, base_currency=settings.BASE_CURRENCY, **kwargs):
        """
        Updates rates for the given backend.
        """
        """TODO: Implement this function"""
        pass


class SimpleExchangeBackend(BaseExchangeBackend):
    """
    Simple backend implementation.
    Assumes JSON response with `rates` key inside.
    """

    def get_rates(self, **params):
        response = self.get_response(**params)
        return self.parse_json(response)["rates"]
