class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def addTime(self, t1, t2):
        total_minutes = t1.hours * 60 + t1.minutes + t2.hours * 60 + t2.minutes
        self.hours = total_minutes // 60
        self.minutes = total_minutes % 60

    def displayTime(self):
        print(f"{self.hours} hour(s) and {self.minutes} minute(s)")

    def displayMinute(self):
        print(f"Total minutes: {self.hours * 60 + self.minutes}")

if __name__ == "__main__":
    try:
        h1 = int(input("Enter hours for Time 1: "))
        m1 = int(input("Enter minutes for Time 1: "))
        h2 = int(input("Enter hours for Time 2: "))
        m2 = int(input("Enter minutes for Time 2: "))

        t1 = Time(h1, m1)
        t2 = Time(h2, m2)
        t3 = Time(0, 0)
        t3.addTime(t1, t2)

        print("Sum of time is:")
        t3.displayTime()
        t3.displayMinute()
    except ValueError:
        print("Invalid input. Please enter integers.")
