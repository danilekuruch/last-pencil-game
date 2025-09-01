from enum import Enum


class PlayerTitle(Enum):
    user = 0
    bot = 1


class BasePlayer:
    def __init__(self, name: str, title: PlayerTitle):
        self.name = name
        self.title = title

    def move(self, count_of_pencils: int) -> int:
        raise NotImplementedError


class UserPlayer(BasePlayer):
    def __init__(self, name: str):
        super().__init__(name, PlayerTitle.user)

    def move(self, count_of_pencils: int) -> int:
        while True:
            try:
                player_choice = int(input())
                if player_choice < 1 or player_choice > 3:
                    raise ValueError
                return player_choice
            except ValueError:
                print("Possible values: '1', '2' or '3'")


class BotPlayer(BasePlayer):
    def __init__(self, name: str):
        super().__init__(name, PlayerTitle.bot)

    def move(self, count_of_pencils: int) -> int:
        match count_of_pencils % 4:
            case 0:
                choice = 3
            case 3:
                choice = 2
            case _:
                choice = 1

        print(choice)
        return choice


class Game:
    def __init__(self):
        self.players = []
        self.count_of_pencils = 0
        self.first_player_index = -1

    def add_player(self, player):
        self.players.append(player)
        return self

    def init_game(self):
        while not bool(self.count_of_pencils):
            try:
                self.count_of_pencils = int(input("How many pencils would you like to use:"))
                if self.count_of_pencils < 1:
                    print("The number of pencils should be positive")
                    continue
            except ValueError:
                print("The number of pencils should be numeric")

        while self.first_player_index == -1:
            first_player_name = input(f"Who wil be the first ({', '.join([player.name for player in self.players])}):")
            for index, player in enumerate(self.players):
                if first_player_name == player.name:
                    self.first_player_index = index
                    break

            if self.first_player_index == -1:
                print("Choose between " + " and ".join([player.name for player in self.players]))

        return self

    def next_player(self):
        self.first_player_index += 1
        if self.first_player_index == len(self.players):
            self.first_player_index = 0

    def finish_move(self, player_choice: int):
        self.next_player()
        self.count_of_pencils -= player_choice

    def validate(self, player_choice: int):
        if player_choice > self.count_of_pencils:
            print("Too many pencils were taken")
            return False

        return True

    def run(self):
        while self.count_of_pencils > 0:
            print("|" * self.count_of_pencils)
            print(f"{self.players[self.first_player_index].name}'s turn!:")

            player_choice = self.players[self.first_player_index].move(self.count_of_pencils)
            if not self.validate(player_choice):
                continue

            self.finish_move(player_choice)

        print(f"{self.players[self.first_player_index].name}'s won!")
        return self


if __name__ == "__main__":
    (Game()
     .add_player(UserPlayer("John"))
     .add_player(BotPlayer("Jack"))
     .init_game()
     .run())
