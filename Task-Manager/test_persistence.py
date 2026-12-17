import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from models.task import Task
from utils.data_manager import DataManager


class PersistenceTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.store = DataManager(directory.name)
        self.file = Path(self.store.tasks_file)

    def test_invalid_tasks_prevent_empty_session(self):
        for damaged in ('[{"title":', '{}', '[{"priority":"low"}]', 'null'):
            with self.subTest(damaged=damaged):
                self.file.write_text(damaged)
                with self.assertRaises(ValueError):
                    self.store.load_tasks()
                self.assertEqual(self.file.read_text(), damaged)

    def test_invalid_stats_prevent_reset(self):
        file = Path(self.store.stats_file)
        file.write_text('{"xp":')
        with self.assertRaises(ValueError):
            self.store.load_stats()
        self.assertEqual(file.read_text(), '{"xp":')

    def test_interrupted_write_preserves_previous_tasks(self):
        self.store.save_tasks([Task("مهمة")])
        with patch("os.replace", side_effect=OSError("disk full")):
            with self.assertRaises(OSError):
                self.store.save_tasks([Task("replacement")])
        self.assertEqual(self.store.load_tasks()[0].title, "مهمة")
        self.assertEqual(list(self.file.parent.iterdir()), [self.file])

    def test_roundtrip(self):
        self.assertEqual(self.store.load_tasks(), [])
        task = Task("تجربة")
        task.mark_completed()
        self.store.save_tasks([task])
        self.assertEqual(self.store.load_tasks(), [task])
        stats = self.store.load_stats()
        stats.xp = 100
        self.store.save_stats(stats)
        self.assertEqual(self.store.load_stats().xp, 100)
