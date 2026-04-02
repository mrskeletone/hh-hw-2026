from __future__ import annotations

from dataclasses import dataclass

from app.users import User
from app.users import LocalUser
from app.users import ForeignUser



LOCAL_PHONE_PREFIX = "+7"


@dataclass(slots=True)
class ActiveCall:
    caller: User
    receiver: User

    @property
    def is_cross_border(self) -> bool:
        return type(self.caller) is not type(self.receiver)


class Switchboard:
    def __init__(self) -> None:
        self._active_calls: list[ActiveCall] = []
        self._count_cross_border_calls:int=0
    
    def register_call(self, raw_call: str) -> ActiveCall:
        '''
        Метод должен принимать только 1 строку и возвращать класс ActiveCall.
        На входе строка должна быть вида "caller_id,caller_name,caller_phone,reciever_id,reciever_name,reciever_phone"

        Например: "1001,Иван Петров,+71234567890,1085,Адам Яковлев,+71255556666"
        '''
        sarr=raw_call.split(",")
        if len(sarr)!=6:
            raise ValueError(f'Ошибочное количество данных для создание звонка, нужно 6 значений!{len(sarr)} в {raw_call}')
        caller_id,caller_name,caller_phone,receiver_id,receiver_name,receiver_phone=sarr
        caller=self._create_user(caller_id,caller_name,caller_phone)
        receiver=self._create_user(receiver_id,receiver_name,receiver_phone)
        active_call=ActiveCall(caller,receiver)
        self._active_calls.append(active_call)
        if active_call.is_cross_border:
            self._count_cross_border_calls+=1
        return active_call

    def get_active_calls_count(self) -> int:
        return len(self._active_calls)

    def get_cross_border_calls_count(self) -> int:
        return self._count_cross_border_calls

    def _create_user(self,user_id:str,name:str,phone:str)->User:
        self._check_phone(phone)
        try:
            uid=int(user_id)
        except:
            raise ValueError(f'Неправильный тип id: {user_id}')
        name=name.strip()
        name=' '.join(name.split())
        self._check_name(name)
        if phone.startswith(LOCAL_PHONE_PREFIX):
           return LocalUser(id=uid,fullname=name,phone=phone)
        else:
           return ForeignUser(id=uid,fullname=name,phone=phone)

    def _check_phone(self,phone:str)->None:
        if not phone.startswith("+"):
            raise ValueError(f'Телефон должен начинаться с +: {phone}')
        if not phone[1:].isdigit():
            raise ValueError(f'Неправильный номер телефона, номер должен содержать только цифры: {phone}')
           
    def _check_name(self,name:str)->None:
        if not name :
            raise ValueError("ФИО не может быть пустым!")
        if not len(name.split()) in (2,3):
            raise ValueError(f'Неправильно ФИО, допустимо ФИ или ФИО: {name}')
        if not all(ch.isalpha() or ch.isspace() for ch in name):
            raise ValueError(f'Неправильно ФИО, должно состоять только из буквы: {name}')
        

    
