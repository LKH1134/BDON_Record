"""Workbook-to-catalog contract; run through catalog.test.mjs in npm test."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.import_data import ROOT, build_catalog, read_workbook


class ImportDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workbook = read_workbook(ROOT / 'Data.xlsx')

    def test_workbook_category_and_shifted_levels(self):
        data = build_catalog(self.workbook)
        self.assertEqual(len(data['songs']), 100)
        self.assertEqual([s['id'] for s in data['strings']], [s['id'] for s in data['songs']])
        songs = {s['id']: s for s in data['songs']}
        names = {s['id']: s for s in data['strings']}
        self.assertEqual(data['songs'][0], {
            'id': 101001, 'band': 'MyGO!!!!!', 'category': '오리지널',
            'levels': {'expert': 25, 'hard': 20, 'normal': 13, 'easy': 9}})
        for song_id, band, category, levels, original, translated in [
                (102007, 'MyGO!!!!!', '커버', (26, 20, 14, 7), 'ノンブレス・オブリージュ', None),
                (202007, 'Ave Mujica', '커버', (25, 17, 11, 7), '怪物', None),
                (502006, '일가 Dumb Rock!', '커버', (23, 17, 14, 7), 'ハレ晴レユカイ', 'Hare Hare Yukai'),
                (201019, 'Ave Mujica', '오리지널', (25, 18, 11, 6), 'ふたつの月 ~Deep Into The Forest~', '두개의 달 ~Deep Into The Forest~'),
                (101019, 'MyGO!!!!!', '오리지널', (24, 17, 13, 7), '世点彩', '세피아'),
                (301018, '무겐다이 뮤타입', '오리지널', (25, 16, 12, 7), 'KEEP ON', 'KEEP ON'),
                (402006, 'millsage', '커버', (26, 18, 13, 8), 'ドラマツルギー', '드라마트루기')]:
            with self.subTest(song_id=song_id):
                self.assertEqual(songs[song_id], {'id': song_id, 'band': band, 'category': category,
                    'levels': dict(zip(('expert', 'hard', 'normal', 'easy'), levels))})
                self.assertEqual(names[song_id]['original'], original)
                if translated: self.assertEqual(names[song_id]['translated'], translated)

    def test_rejects_malformed_ids_and_classification(self):
        for changes in [
            {'A': 1001}, {'A': 101000}, {'A': 1010001}, {'A': 103001},
            {'A': 103001, 'C': None}, {'A': 201999}, {'C': '커버'}, {'C': None},
            {'B': ''}, {'B': 'Ave Mujica'}, {'A': 601002}, {'A': 101999},
            {'D': 51}, {'D': 1.5}, {'G': None}]:
            with self.subTest(changes=changes):
                workbook = deepcopy(self.workbook)
                workbook['Songs'][1].update(changes)
                with self.assertRaises(ValueError):
                    build_catalog(workbook)

    def test_song_and_name_rows_must_match(self):
        workbook = deepcopy(self.workbook)
        workbook['Strings'][1]['A'] = 199999
        with self.assertRaises(ValueError):
            build_catalog(workbook)
        workbook = deepcopy(self.workbook)
        workbook['Strings'].append({'A': 101999, 'B': '없는 곡', 'C': None})
        with self.assertRaisesRegex(ValueError, 'Strings without a song'):
            build_catalog(workbook)

    def test_duplicate_ids_and_old_header_are_rejected(self):
        for sheet, row in [('Songs', 1), ('Strings', 1)]:
            workbook = deepcopy(self.workbook)
            workbook[sheet].append(deepcopy(workbook[sheet][row]))
            with self.subTest(sheet=sheet), self.assertRaises(ValueError):
                build_catalog(workbook)
        workbook = deepcopy(self.workbook)
        workbook['Songs'][0]['B'] = '곡 이름 index'
        with self.assertRaises(ValueError):
            build_catalog(workbook)

    def test_numeric_order_and_other_band(self):
        workbook = deepcopy(self.workbook)
        workbook['Songs'][1:] = reversed(workbook['Songs'][1:])
        data = build_catalog(workbook)
        self.assertEqual([s['id'] for s in data['songs']], sorted(s['id'] for s in data['songs']))
        self.assertEqual(data['songs'][-1]['id'], 601001)
        self.assertEqual(data['songs'][-1]['band'], 'CRYCHIC')
        self.assertEqual(data['songs'][-1]['category'], '오리지널')


if __name__ == '__main__':
    unittest.main()
