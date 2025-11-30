from abc import ABC, abstractmethod


class Flight(ABC):
    def __init__(self, flight_id, destination, price, capacity):
        self._flight_id = flight_id
        self._destination = destination
        self._price = price
        self._capacity = capacity
        self._booked_seats = 0

    @property
    def book_flight(self):
        pass

    @property
    def unbook_flight(self):
        pass

    @property
    def booked_seats(self):
        pass

    @property
    def capacity(self):
        pass

    @property
    def is_fully_booked(self):
        pass
