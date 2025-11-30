from TicketBooking import TicketBooking


class AirLine:

    def __init__(self, name):
        self._name = name
        self._flights = []
        self._bookings = []

    @property
    def name(self):
        return self._name

    @property
    def flights(self):
        for flight in self._flights:
            print(f"Járatszám: {flight.flight_id}, Célállomás: {flight.destination}, Ár: {flight.price} HUF, Foglalt? *** {flight.is_booked} ***")

    @flights.setter
    def flights(self, new_flights):
        self._flights.append(new_flights)

    def add_flight(self, flight):
        self._flights.append(flight)

    def display_all_flights(self):
        if not self._flights:
            print("Nincs felvett járat.")
            return

        print("*** JÁRATOK ***")
        for flight in self._flights:
            print(f"Járatszám: {flight.flight_id}, Cél: {flight.destination}, Ár: {flight.price} HUF, Foglalt hely: {flight.booked_seats}/{flight.capacity}, Teljesen foglalt? *** {flight.is_fully_booked} ***")
        print("----------------------")


    def book_by_flight_id(self, flight_id):
        for flight in self._flights:
            if flight.flight_id == flight_id:
                new_booking = TicketBooking(flight)

                if new_booking.is_successful:
                    self._bookings.append(new_booking)
                    return new_booking.total_price
                else:
                    return None

        print(f"Hiba: Járat ({flight_id}) nem található.")
        return None

    def display_all_bookings(self):
        if not self._bookings:
            print("Nincsenek aktív foglalások.")
            return

        print("*** AKTÍV FOGLALÁSOK ***")
        for booking in self._bookings:
            print(booking.get_ticket_info())
        print("------------------------")

    def unbook_by_flight_id(self, flight_id):
        for flight in self._flights:
            if flight.flight_id == flight_id:
                flight.unbook_flight()