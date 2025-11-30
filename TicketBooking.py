from Flight import Flight

class TicketBooking:

    next_booking_id = 1000

    def __init__(self, flight: Flight):
        self._booking_id = TicketBooking.next_booking_id
        self._flight = flight
        self._is_successful = self._flight.book_flight()
        if self._is_successful:
            TicketBooking.next_booking_id += 1

    @property
    def booking_id(self):
        return self._booking_id

    @property
    def flight(self):
        return self._flight

    @property
    def is_successful(self):
        return self._is_successful

    @property
    def total_price(self):
        return self._flight.price

    def get_ticket_info(self):
        if not self._is_successful:
            return f"A foglalás ({self._booking_id}) sikertelen volt (a járat foglalt volt)."
        return (
            f"=== Jegy ID: {self._booking_id} ===\n"
            f"  Járat ID: {self._flight.flight_id} | Cél: {self._flight.destination}\n"
            f"  Fizetendő: {self.total_price} HUF\n"
            f"========================="
        )

    def __str__(self):
        return self.get_ticket_info()




