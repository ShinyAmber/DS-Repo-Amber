import pytest

from fastapi_project.testing.fixtures_intro import Address, Hair, Person


@pytest.fixture
def address():
    return Address(
        street_address="Maria de Molina 31",
        postal_code="12345",
        city="Madrid",
        country="Spain",
    )


@pytest.fixture
def person(address):
    return Person(
        first_name="John",
        last_name="Doe",
        glasses=False,
        hair=Hair.BROWN_HAIR,
        birthdate="1980-01-01",
        interests=["travel", "music"],
        address=address,
    )


def test_address_country(address):
    assert address.country == "Spain"


def test_person_first_name(person):
    assert person.first_name == "John"


def test_person_address_city(person):
    assert person.address.city == "Madrid"
