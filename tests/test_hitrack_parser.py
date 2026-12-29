from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from Hitrava import HiTrackFile


class HiTrackParserTests(unittest.TestCase):
    def test_ignores_running_course_action_summary_separator(self):
        hitrack_data = (
            'tp=lbs;k=0;lat=37.522218;lon=122.085948;alt=2.001;t=1765577696;\n'
            '\n'
            'actionSummary=[{"actionId":"RD002","finishedAct":300}]\n'
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            hitrack_path = Path(temp_dir) / 'HiTrack_20251213_061439'
            hitrack_path.write_text(hitrack_data, encoding='utf-8')

            activity = HiTrackFile(str(hitrack_path)).parse()

        self.assertEqual(len(activity.data_dict), 1)
        self.assertIn('gps', activity.activity_params)


if __name__ == '__main__':
    unittest.main()
