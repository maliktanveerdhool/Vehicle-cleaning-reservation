import reflex as rx
from typing import TypedDict, Optional
import datetime
import uuid


class Service(TypedDict):
    name: str
    description: str
    price: float
    duration: int
    icon: str


class Booking(TypedDict):
    id: str
    service: Service
    date: str
    time: str
    name: str
    email: str
    phone: str
    status: str


class BookingState(rx.State):
    services: list[Service] = [
        {
            "name": "Basic Wash",
            "description": "A thorough exterior wash and dry.",
            "price": 25.0,
            "duration": 30,
            "icon": "car",
        },
        {
            "name": "Premium Wash",
            "description": "Basic wash plus interior vacuum and wipe down.",
            "price": 45.0,
            "duration": 60,
            "icon": "sparkles",
        },
        {
            "name": "Deluxe Detail",
            "description": "Premium wash plus wax, tire shine, and window cleaning.",
            "price": 75.0,
            "duration": 90,
            "icon": "gem",
        },
        {
            "name": "Ultimate Detail",
            "description": "The works: full interior and exterior deep clean and protection.",
            "price": 120.0,
            "duration": 180,
            "icon": "rocket",
        },
    ]
    bookings: list[Booking] = []
    selected_service: Service | None = None
    selected_date: str | None = None
    selected_time: str | None = None
    name: str = ""
    email: str = ""
    phone: str = ""
    booking_step: int = 1
    search_query: str = ""
    filter_status: str = "All"
    selected_booking_id: str | None = None
    show_booking_modal: bool = False

    @rx.var
    def filtered_bookings(self) -> list[Booking]:
        bookings = self.bookings
        if self.filter_status != "All":
            bookings = [
                b for b in bookings if b["status"].lower() == self.filter_status.lower()
            ]
        if self.search_query:
            query = self.search_query.lower()
            bookings = [
                b
                for b in bookings
                if query in b["name"].lower()
                or query in b["email"].lower()
                or query in b["service"]["name"].lower()
            ]
        return bookings

    @rx.var
    def has_selected_service(self) -> bool:
        return self.selected_service is not None

    @rx.var
    def has_selected_date_and_time(self) -> bool:
        return self.selected_date is not None and self.selected_time is not None

    @rx.var
    def is_customer_form_valid(self) -> bool:
        return bool(self.name and self.email and ("@" in self.email) and self.phone)

    @rx.var
    def next_button_enabled(self) -> bool:
        if self.booking_step == 1:
            return self.has_selected_service
        if self.booking_step == 2:
            return self.has_selected_date_and_time
        if self.booking_step == 3:
            return self.is_customer_form_valid
        return True

    @rx.var
    def next_button_text(self) -> str:
        if self.booking_step == 1:
            return "Next: Choose Date & Time"
        if self.booking_step == 2:
            return "Next: Enter Your Details"
        if self.booking_step == 3:
            return "Next: Confirm Booking"
        return "Complete Booking"

    @rx.var
    def selected_service_price(self) -> str:
        if self.selected_service:
            return f"${self.selected_service['price']:.2f}"
        return "$0.00"

    @rx.var
    def available_dates(self) -> list[str]:
        today = datetime.date.today()
        return [
            (today + datetime.timedelta(days=i)).strftime("%a, %b %d")
            for i in range(14)
        ]

    @rx.var
    def available_times(self) -> list[str]:
        times = []
        start_time = datetime.datetime.strptime("09:00", "%H:%M")
        end_time = datetime.datetime.strptime("18:00", "%H:%M")
        while start_time < end_time:
            times.append(start_time.strftime("%I:%M %p"))
            start_time += datetime.timedelta(minutes=30)
        return times

    @rx.event
    def select_service(self, service: Service):
        self.selected_service = service

    @rx.event
    def select_date(self, date: str):
        self.selected_date = date

    @rx.event
    def select_time(self, time: str):
        self.selected_time = time

    @rx.event
    def set_filter_status(self, status: str):
        self.filter_status = status

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def view_booking_details(self, booking_id: str):
        self.selected_booking_id = booking_id
        self.show_booking_modal = True

    @rx.event
    def close_booking_modal(self):
        self.show_booking_modal = False
        self.selected_booking_id = None

    @rx.event
    def update_booking_status(self, booking_id: str, status: str):
        for i, booking in enumerate(self.bookings):
            if booking["id"] == booking_id:
                self.bookings[i]["status"] = status
                break
        yield rx.toast.info(f"Booking status updated to {status}.")

    @rx.event
    def cancel_booking(self, booking_id: str):
        for i, booking in enumerate(self.bookings):
            if booking["id"] == booking_id:
                self.bookings[i]["status"] = "Cancelled"
                break
        self.show_booking_modal = False
        self.selected_booking_id = None
        yield rx.toast.warning("Booking has been cancelled.")

    @rx.event
    def delete_booking(self, booking_id: str):
        self.bookings = [b for b in self.bookings if b["id"] != booking_id]
        yield rx.toast.error("Booking has been deleted.")

    @rx.event
    def next_step(self):
        self.booking_step += 1

    @rx.event
    def previous_step(self):
        self.booking_step -= 1

    @rx.event
    def reset_selection(self):
        self.selected_service = None
        self.selected_date = None
        self.selected_time = None
        self.name = ""
        self.email = ""
        self.phone = ""
        self.booking_step = 1

    @rx.event
    def confirm_booking(self):
        if self.selected_service and self.selected_date and self.selected_time:
            new_booking = {
                "id": str(uuid.uuid4()),
                "service": self.selected_service,
                "date": self.selected_date,
                "time": self.selected_time,
                "name": self.name,
                "email": self.email,
                "phone": self.phone,
                "status": "Confirmed",
            }
            self.bookings.append(new_booking)
        yield rx.toast.success("Booking confirmed! Check your email for details.")
        self.reset_selection()