from AirLine import AirLine
from InternalFlight import InternalFlight
from InternationalFlight import InternationalFlight

class BookingSystem:

    def __init__(self):
        self._airline = AirLine("Best AirLine")
        self._init_data()

    def _init_data(self):
        flight_100 = InternalFlight(100, "Debrecen", 25000, 3)
        flight_200 = InternationalFlight(200, "Stuttgart", 55000, 4)
        flight_201 = InternationalFlight(201, "Milánó", 35000, 6)

        self._airline.add_flight(flight_100)
        self._airline.add_flight(flight_200)
        self._airline.add_flight(flight_201)

        self._airline.book_by_flight_id(100)
        self._airline.book_by_flight_id(100)
        self._airline.book_by_flight_id(100)
        self._airline.book_by_flight_id(200)
        self._airline.book_by_flight_id(200)
        self._airline.book_by_flight_id(201)


    def user_interact(self):
        while True:
            print("---------------------")
            print("1. Járatok listázása")
            print("2. Foglalás")
            print("3. Lemondás")
            print("4. Foglalások listája")
            print("5. Kilépés")

            try:
                menu = input("Válaszz a fenti menüpontokból: ")
                print("---------------------")
                if menu == "1":
                    self._airline.display_all_flights()
                elif menu == "2":
                    flight_number = int(input("Add meg a foglalandó járatszámot: "))
                    ticket_price = self._airline.book_by_flight_id(flight_number)
                    if ticket_price is not None:
                        print ("Sikeres foglalás")
                        print(f"Fizetendő összeg: *** {ticket_price} HUF ***")
                elif menu == "3":
                    flight_number = int(input("Add meg a lemondandó járatszámot: "))
                    self._airline.unbook_by_flight_id(flight_number)
                elif menu == "4":
                    self._airline.display_all_bookings()
                elif menu == "5":
                    break
                else:
                    print("Hiba: Érvénytelen menüpont. Kérlek, válassz 1 és 5 között.")

            except ValueError:
                print("Hiba: Kérlek, érvényes, egész számot adj meg a járatszámhoz!")


booking_system = BookingSystem()
booking_system.user_interact()
