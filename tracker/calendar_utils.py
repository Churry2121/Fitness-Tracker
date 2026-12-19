import calendar

# Python's built-in calendar.HTMLCalendar
class WorkoutCalendar(calendar.HTMLCalendar):
    def __init__(self, workout_days):
        super().__init__(firstweekday=6)  # start weeks on Sunday
        self.workout_days = workout_days  # set of day numbers, e.g. {1, 3, 7}

    def formatday(self, day, weekday):
        if day == 0:  # padding days from adjacent months
            return '<td class="noday">&nbsp;</td>'
        css = self.cssclasses[weekday] # ['mon', 'tue', ...]
        if day in self.workout_days:
            css += ' workout' # appends workout to ['mon', 'tue', ...]
        return f'<td class="{css}">{day}</td>'