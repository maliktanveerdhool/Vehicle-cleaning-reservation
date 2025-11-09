import reflex as rx
from app.states.booking_state import BookingState, Booking, Service
from typing import TypedDict
import datetime
from collections import defaultdict
import logging


class RevenueData(TypedDict):
    name: str
    revenue: float


class BookingsOverTimeData(TypedDict):
    date: str
    count: int


class AdminState(rx.State):
    @rx.var
    async def total_bookings(self) -> int:
        booking_state = await self.get_state(BookingState)
        return len(booking_state.bookings)

    @rx.var
    async def total_revenue(self) -> str:
        booking_state = await self.get_state(BookingState)
        revenue = sum(
            (
                b["service"]["price"]
                for b in booking_state.bookings
                if b["status"] == "Completed"
            )
        )
        return f"${revenue:.2f}"

    @rx.var
    async def pending_bookings(self) -> int:
        booking_state = await self.get_state(BookingState)
        return len([b for b in booking_state.bookings if b["status"] == "Confirmed"])

    @rx.var
    async def completed_bookings(self) -> int:
        booking_state = await self.get_state(BookingState)
        return len([b for b in booking_state.bookings if b["status"] == "Completed"])

    @rx.var
    async def revenue_by_service(self) -> list[RevenueData]:
        booking_state = await self.get_state(BookingState)
        revenue_map = defaultdict(float)
        for b in booking_state.bookings:
            if b["status"] == "Completed":
                revenue_map[b["service"]["name"]] += b["service"]["price"]
        return [
            {"name": name, "revenue": revenue}
            for name, revenue in sorted(
                revenue_map.items(), key=lambda item: item[1], reverse=True
            )
        ]

    @rx.var
    async def bookings_over_time(self) -> list[BookingsOverTimeData]:
        booking_state = await self.get_state(BookingState)
        counts = defaultdict(int)
        for b in booking_state.bookings:
            try:
                date_obj = datetime.datetime.strptime(b["date"], "%a, %b %d").replace(
                    year=datetime.date.today().year
                )
                date_str = date_obj.strftime("%Y-%m-%d")
                counts[date_str] += 1
            except ValueError as e:
                logging.exception(f"Error parsing date: {e}")
                continue
        sorted_dates = sorted(counts.keys())
        return [{"date": date, "count": counts[date]} for date in sorted_dates]