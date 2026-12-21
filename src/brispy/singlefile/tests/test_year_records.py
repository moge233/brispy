#! python3


from unittest import TestCase

from brispy.singlefile import SingleFileRecordWithYear
from brispy.singlefile.horse import SingleFileHorseStats
from .rowbuilder import build_row


class TestYearRecords(TestCase):
    """This year's and last year's records keep each field in its place."""

    def test_each_field_lands_in_its_place(self):
        row = build_row(
            '0',
            CURRENT_YEAR='2025',
            CURRENT_YEAR_STARTS='9',
            CURRENT_YEAR_WINS='4',
            CURRENT_YEAR_PLACES='3',
            CURRENT_YEAR_SHOWS='1',
            CURRENT_YEAR_EARNINGS='14910',
            PREVIOUS_YEAR='2024',
            PREVIOUS_YEAR_STARTS='8',
            PREVIOUS_YEAR_WINS='0',
            PREVIOUS_YEAR_PLACES='2',
            PREVIOUS_YEAR_SHOWS='5',
            PREVIOUS_YEAR_EARNINGS='18480',
        )
        stats = SingleFileHorseStats.create(row)
        self.assertEqual(
            stats.current_year_record,
            SingleFileRecordWithYear(
                starts=9, wins=4, places=3, shows=1, earnings=14910, year=2025
            ),
        )
        self.assertEqual(
            stats.previous_year_record,
            SingleFileRecordWithYear(
                starts=8, wins=0, places=2, shows=5, earnings=18480, year=2024
            ),
        )
