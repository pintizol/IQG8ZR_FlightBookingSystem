from Flight import Flight

class InternalFlight(Flight):

    def __init__(self, flight_id, destination, price, capacity):
        super().__init__(flight_id, destination, price, capacity)

    @property
    def flight_id(self):
        return self._flight_id

    @property
    def destination(self):
        return self._destination

    @property
    def price(self):
        return self._price

    @property
    def is_booked(self):
        return self._is_booked

    def book_flight(self):
        if self._booked_seats < self._capacity:
            self._booked_seats += 1
            return True
        else:
            return False

    def unbook_flight(self):
        if self._booked_seats > 0:
            self._booked_seats -= 1
            print("Sikeres lemondás")
            print(f"Belföldi járat ID: {self._flight_id}. Szabad hely: {self._capacity - self._booked_seats}")
            return True
        else:
            print(f"Hiba, a Belföldi járat ({self._flight_id}) nem volt foglalt.")
            return False

    @property
    def booked_seats(self):
        return self._booked_seats

    @property
    def capacity(self):
        return self._capacity

    @property
    def is_fully_booked(self):
        return self._booked_seats >= self._capacity

