import unittest
from PyQt6.QtCore import QCoreApplication
from utils.pomodoro_timer import PomodoroTimer


class TimerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QCoreApplication.instance() or QCoreApplication([])

    def test_skip_is_not_a_completion(self):
        timer = PomodoroTimer()
        earned = []
        timer.session_completed.connect(lambda: earned.append(True))
        timer.skip()
        self.assertTrue(timer.is_break)
        self.assertEqual(timer.get_time_string(), "05:00")
        self.assertEqual(timer.sessions_completed, 0)
        self.assertFalse(earned)
        timer.skip()
        self.assertTrue(timer.is_work_session())
        self.assertEqual(timer.get_time_string(), "25:00")

    def test_finish_on_zero_and_keep_pause(self):
        timer = PomodoroTimer(1)
        for n in range(1, 5):
            timer.start()
            timer._tick()
            timer.pause()
            timer._tick()
            self.assertEqual(timer.remaining_time, 59)
            timer.start()
            for _ in range(59):
                timer._tick()
            self.assertEqual(timer.sessions_completed, n)
            self.assertEqual(timer.remaining_time, 900 if n == 4 else 300)
            self.assertFalse(timer.is_running)
            timer.skip()
