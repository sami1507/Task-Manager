import os
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PyQt6.QtWidgets import QApplication, QMessageBox

from models.task import TaskStatus
from ui.main_window import MainWindow
from ui.task_dialog import TaskDialog


class TaskFormTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(directory.name)

    def test_invalid_input_keeps_draft_and_deadline_is_optional(self):
        form = TaskDialog()
        form.title_input.setText("   ")
        form.accept()
        self.assertEqual(form.result(), 0)
        form.title_input.setText("Review")
        form.time_input.setText("abc")
        form.accept()
        self.assertEqual(form.result(), 0)
        self.assertEqual(form.title_input.text(), "Review")
        form.time_input.setText("20")
        form.accept()
        self.assertEqual(form.result(), 1)
        self.assertIsNone(form.get_task().due_date)
        form.has_due_date.setChecked(True)
        self.assertIsNotNone(form.get_task().due_date)

    def test_dialog_and_checkbox_share_credit_and_filter(self):
        window = MainWindow()
        form = TaskDialog(window)
        form.title_input.setText("Review")
        form.status_combo.setCurrentIndex(2)
        form.accept()
        with patch("ui.main_window.TaskDialog", return_value=form), patch.object(form, "exec", return_value=1):
            window._add_task()
        self.assertEqual(window.stats.total_tasks_completed, 1)
        window._filter_tasks(TaskStatus.COMPLETED)
        row = window.task_list.itemWidget(window.task_list.item(0))
        row.checkbox.click()
        self.assertTrue(window.task_list.item(0).isHidden())
        self.assertTrue(window.close())
        reopened = MainWindow()
        reopened.task_list.itemWidget(reopened.task_list.item(0)).checkbox.click()
        self.assertEqual(reopened.stats.total_tasks_completed, 1)
        with patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.No):
            reopened._delete_task(reopened.tasks[0])
        self.assertEqual(len(reopened.tasks), 1)
        self.assertTrue(reopened.close())
