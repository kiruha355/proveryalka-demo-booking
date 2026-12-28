"""Мини-сервис бронирования переговорной комнаты (пример для разбора Git-репозитория)."""
from dataclasses import dataclass


@dataclass
class RoomBooking:
    status: str = "free"       # free | reserved | occupied | cancelled
    approved: bool = False
    key_issued: bool = False

    def reserve(self) -> None:
        if self.status != "free":
            raise ValueError("Комната уже занята или отменена")
        self.status = "reserved"

    def approve(self) -> None:
        if self.status != "reserved":
            raise ValueError("Согласовать можно только созданную бронь")
        self.approved = True

    def issue_key(self) -> None:
        if not self.approved:
            raise ValueError("Ключ выдаётся только после согласования")
        self.key_issued = True
        self.status = "occupied"

    def cancel(self) -> None:
        # Намеренный пробел: отмена разрешена даже когда ключ уже выдан,
        # и флаг approved/key_issued не сбрасывается.
        if self.status == "free":
            raise ValueError("Нечего отменять")
        self.status = "cancelled"
