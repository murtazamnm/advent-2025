class DayThree:
    def __init__(self, file_path):
        self.file_path = file_path
        self.joltage = 0

    def load_data(self):
        with open(self.file_path, "r") as file:
            data = file.readlines()
        self.data = [line.strip() for line in data]

    def get_best_battery_order(self, batteries):
        while len(batteries) > 12:
            best_voltage = 0
            best_idx = 0
            for i in range(len(batteries)):
                val = int("".join(map(str, batteries[:i] + batteries[i + 1 :])))
                if val > best_voltage:
                    best_voltage = val
                    best_idx = i
            batteries.pop(best_idx)
        return batteries

    def select_batteries(self):
        for battery_bank in self.data:
            batteries = [int(battery) for battery in list(battery_bank)]
            self.get_best_battery_order(batteries)
            self.joltage += int("".join(map(str, batteries)))


def main():
    d1 = DayThree("inp.txt")
    d1.load_data()
    d1.select_batteries()
    print(f"Total Joltage: {d1.joltage}")


if __name__ == "__main__":
    main()
