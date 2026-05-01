import abc
from typing import List
from pydantic import BaseModel, Field, ValidationError


class Princess(abc.ABC):
    @abc.abstractmethod
    def do_princess_stuff(self):
        pass


class MagicalPrincess(Princess):
    @abc.abstractmethod
    def do_magical_thing(self):
        pass


class Party(BaseModel):
    title: str = Field(min_length=1)
    guests: List[str] = Field(min_length=1)


class Console:
    def ask(self, message: str) -> str:
        return input(message)

    def show(self, message: str):
        print(message)


class Anna(Princess):
    def __init__(self):
        self.parties: list[Party] = []

    def plan_party(self, party: Party):
        self.parties.append(party)

    def do_princess_stuff(self):
        print("Anna is ready to organize events.")


class Elsa(MagicalPrincess):
    def __freeze_stuff(self):
        print("Elsa creates an ice fountain 🧊")

    def do_princess_stuff(self):
        self.do_magical_thing()

    def do_magical_thing(self):
        self.__freeze_stuff()


class PartyPlanner:
    def __init__(self, anna: Anna, console: Console):
        self.anna = anna
        self.console = console

    def create_party(self):
        try:
            title = self.console.ask("> Party title: ")
            guest_count = int(self.console.ask("> Number of guests: "))

            guests = []
            for i in range(guest_count):
                guest = self.console.ask(f"> Guest {i + 1}: ")
                guests.append(guest)

            party = Party(title=title, guests=guests)
            self.anna.plan_party(party)

            self.console.show(f"Party '{party.title}' planned successfully.")

        except ValueError:
            self.console.show("Guest count must be a number.")

        except ValidationError as e:
            self.console.show(f"Invalid party data: {e}")

class KingdomController:
    def __init__(self, anna, elsa, planner, console):
        self.anna = anna
        self.elsa = elsa
        self.planner = planner
        self.console = console

    def run(self):
        self.console.show("Welcome to Arendelle ❄️")

        while True:
            choice = self.console.ask(
                "\n1. Use Elsa's magic\n"
                "2. Plan a party (Anna)\n"
                "3. Exit\n> "
            )

            if choice == "1":
                self.elsa.do_princess_stuff()

            elif choice == "2":
                self.planner.create_party()

            elif choice == "3":
                self.console.show("Goodbye 👋")
                break

            else:
                self.console.show("Invalid choice.")
class Kingdom:
    def __init__(self):
        self.console = Console()

        self.anna = Anna()
        self.elsa = Elsa()

        self.party_planner = PartyPlanner(
            anna=self.anna,
            console=self.console
        )

        self.controller = KingdomController(
            anna=self.anna,
            elsa=self.elsa,
            planner=self.party_planner,
            console=self.console
        )

    def run(self):
        self.controller.run()
if __name__ == "__main__":
    console = Console()

    anna = Anna()
    elsa = Elsa()

    party_planner = PartyPlanner()

    kingdom = Kingdom(
        royal_members=[anna, elsa],
        party_planner=party_planner,
        console=console
    )

    kingdom.run()