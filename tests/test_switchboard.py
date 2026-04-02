import pytest

from app.switchboard import Switchboard
from app.users import ForeignUser, LocalUser


def test_register_call_creates_local_and_foreign_users() -> None:
    switchboard = Switchboard()

    active_call = switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,John Smith,+15551234567"
    )

    assert isinstance(active_call.caller, LocalUser)
    assert isinstance(active_call.receiver, ForeignUser)
    assert active_call.caller.id == 1
    assert active_call.receiver.id == 2


def test_register_call_counts_active_calls() -> None:
    switchboard = Switchboard()

    switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,Petr Petrov,+78880000000"
    )
    switchboard.register_call(
        "3,John Smith,+15551234567,4,Jane Doe,+33123456789"
    )

    assert switchboard.get_active_calls_count() == 2

def test_register_call_space_in_name() -> None:
    switchboard = Switchboard()

    switchboard.register_call(
        "1,Ivan   Ivanov,+79990000000,2,   Petr Petrov Petrovich   ,+78880000000"
    )
    assert switchboard.get_active_calls_count() == 1
    assert switchboard._active_calls[0].caller.fullname == "Ivan Ivanov"
    assert switchboard._active_calls[0].receiver.fullname == "Petr Petrov Petrovich"

def test_register_call_counts_calls_between_local_and_foreign_users() -> None:
    switchboard = Switchboard()

    switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,John Smith,+15551234567"
    )
    switchboard.register_call(
        "3,Petr Petrov,+78880000000,4,Maria Petrova,+79991112233"
    )
    switchboard.register_call(
        "5,Jane Doe,+33123456789,6,Alex Doe,+442012345678"
    )

    assert switchboard.get_active_calls_count() == 3
    assert switchboard.get_cross_border_calls_count() == 1

def test_register_call_throw_exception_trouble_in_count_data() -> None:
    switchboard = Switchboard()
    with pytest.raises(ValueError,match="Ошибочное количество данных для создание звонка, нужно 6 значений"):
                       switchboard.register_call("1,Ivan Ivanov,+79990000000,2,John Smith")

def test_register_call_throw_exception_trouble_in_id() -> None:
    switchboard = Switchboard()
    with pytest.raises(ValueError,match="Неправильный тип id"):
                       switchboard.register_call("1d,Ivan Ivanov,+79990000000,2,John Smith,+33123456789")

def test_register_call_throw_exception_if_phone_valueError()->None:
    switchboard = Switchboard()
    with pytest.raises(ValueError,match="Неправильный номер телефона"):
                       switchboard.register_call("1,Ivan Ivanov,+7999000000d,2,John Smith,+33123456789")
    with pytest.raises(ValueError,match="Телефон должен начинаться с +"):
                       switchboard.register_call("1,Ivan Ivanov,7999000000,2,John Smith,+33123456789") 

def test_register_call_throw_exception_if_name_valueError()->None:
    switchboard = Switchboard()
    with pytest.raises(ValueError,match="ФИО не может быть пустым!"):
                       switchboard.register_call("1,,+7999000000,2,John Smith,+33123456789")
    with pytest.raises(ValueError,match="ФИО не может быть пустым!"):
                       switchboard.register_call("1, ,+7999000000,2,John Smith,+33123456789")
    with pytest.raises(ValueError,match="Неправильно ФИО, допустимо ФИ или ФИО:"):
                       switchboard.register_call("1,  Ivan Ivanov   ,+7999000000,2,John Smith asd asd,+33123456789")
    

