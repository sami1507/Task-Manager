import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from models.task import Task, TaskStatus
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

    def test_second_write_failure_recovers_the_pair_on_restart(self):
        import os
        stats = self.store.load_stats()
        self.store.save_tasks([Task("Old")])
        self.store.save_stats(stats)
        stats.xp = 15
        original = os.replace

        def fail_stats(source, destination):
            if destination == self.store.stats_file:
                raise OSError("disk full")
            original(source, destination)

        with patch("os.replace", side_effect=fail_stats):
            with self.assertRaises(OSError):
                self.store.save_all([Task("New")], stats)
        for _ in range(2):
            reopened = DataManager(self.file.parent)
            self.assertEqual(reopened.load_tasks()[0].title, "New")
            self.assertEqual(reopened.load_stats().xp, 15)
            self.assertFalse(Path(reopened.journal_file).exists())

    def test_invalid_recovery_record_cannot_overwrite_good_files(self):
        self.store.save_tasks([Task("Keep")])
        self.store.save_stats(self.store.load_stats())
        for bad in ('{', '{"tasks":[],"stats":{}}', 'null'):
            with self.subTest(bad=bad):
                Path(self.store.journal_file).write_text(bad)
                with self.assertRaises(ValueError):
                    DataManager(self.file.parent)
                self.assertIn("Keep", self.file.read_text())
                self.assertEqual(Path(self.store.journal_file).read_text(), bad)

    def test_failed_journal_write_does_not_change_either_file(self):
        stats = self.store.load_stats()
        self.store.save_all([Task("Old")], stats)
        stats.xp = 5
        with patch("os.replace", side_effect=OSError("disk full")):
            with self.assertRaises(OSError):
                self.store.save_all([Task("New")], stats)
        reopened = DataManager(self.file.parent)
        self.assertEqual(reopened.load_tasks()[0].title, "Old")
        self.assertEqual(reopened.load_stats().xp, 0)

    def test_first_completion_only_across_reopen_and_reload(self):
        task = Task("Review", status=TaskStatus.COMPLETED)
        self.assertTrue(task.apply_status())
        stamp = task.completed_at
        self.assertIsNotNone(stamp)
        self.assertFalse(task.apply_status())
        self.assertEqual(task.completed_at, stamp)
        legacy = task.to_dict()
        legacy.pop("completion_credited")
        self.assertFalse(Task.from_dict(legacy).apply_status())
        task.status = TaskStatus.TODO
        self.assertFalse(task.apply_status())
        self.assertIsNone(task.completed_at)
        self.store.save_tasks([task])
        restored = self.store.load_tasks()[0]
        restored.status = TaskStatus.COMPLETED
        self.assertFalse(restored.apply_status())
        self.assertIsNotNone(restored.completed_at)
