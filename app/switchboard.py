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

    def register_call(self, raw_call: str) -> ActiveCall:
        '''
        Метод должен принимать только 1 строку и возвращать класс ActiveCall.
        На входе строка должна быть вида "caller_id,caller_name,caller_phone,reciever_id,reciever_name,reciever_phone"

        Например: "1001,Иван Петров,+71234567890,1085,Адам Яковлев,+71255556666"
        '''
        sarr=raw_call.split(",")
        if(len(sarr)!=6):
            raise ValueError(f'Недостаточно данных для создание звонка!{len(sarr)} в {raw_call}')
        caller_id,caller_name,caller_phone,reciever_id,reciever_name,reciever_phone=sarr
        caller=self._create_user(caller_id,caller_name,caller_phone)
        reciever=self._create_user(reciever_id,reciever_name,reciever_phone)
        activeCall=ActiveCall(caller,reciever)
        self._active_calls.append(activeCall)
        return activeCall

    def get_active_calls_count(self) -> int:
        return len(self._active_calls)

    def get_cross_border_calls_count(self) -> int:
        return sum(1 for x in self._active_calls if x.is_cross_border)

    def _create_user(self,id,name,phone)->User:
        try:
            uid=int(id)
        except:
            raise ValueError(f'Неправильный тип id: {id}')
        if(phone.startswith(LOCAL_PHONE_PREFIX)):
           return LocalUser(id=int(id),fullname=name,phone=phone)
        else:
           return ForeignUser(id=int(id),fullname=name,phone=phone)

    
