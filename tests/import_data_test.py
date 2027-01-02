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
        self.assertEqual(list(data), ['source', 'generatedAt', 'songs'])
        self.assertEqual(len(data['songs']), 110)
        songs = {s['id']: s for s in data['songs']}
        self.assertEqual(data['songs'][0], {
            'id': 101001, 'original': '迷星叫', 'translated': '헤매는 노래', 'band': 'MyGO!!!!!',
            'category': '오리지널', 'levels': {'expert': 25, 'hard': 20, 'normal': 13, 'easy': 9},
            'youtubeUrl': 'https://www.youtube.com/results?search_query=迷星叫 アワーノーツ'})
        for song_id, band, category, levels, original, translated in [
                (101022, 'MyGO!!!!!', '오리지널', (26, 22, 15, 8), '黒のバースデイ(MyGO!!!!! ver.)', '검은 버스데이(MyGO!!!!! ver.)'),
                (201021, 'Ave Mujica', '오리지널', (23, 19, 13, 9), '潜在表明(Ave Mujica ver.)', '잠재표명(Ave Mujica ver.)'),
                (302007, '무겐다이 뮤타입', '커버', (25, 19, 14, 6), 'ハム太郎とっとこうた', 'HAMUTAROU TOTTOKOUTA'),
                (502007, '일가 Dumb Rock!', '커버', (29, 23, 15, 7), 'オーバーライド', '오버라이드'),
                (102008, 'MyGO!!!!!', '커버', (24, 18, 15, 7), 'Henceforth', 'Henceforth'),
                (102007, 'MyGO!!!!!', '커버', (26, 20, 14, 7), 'ノンブレス・オブリージュ', None),
                (202008, 'Ave Mujica', '커버', (28, 22, 14, 8), 'モエチャッカファイア', '차가운상어아가씨'),
                (202007, 'Ave Mujica', '커버', (25, 17, 11, 7), '怪物', None),
                (502006, '일가 Dumb Rock!', '커버', (23, 17, 14, 7), 'ハレ晴レユカイ', 'Hare Hare Yukai'),
                (201019, 'Ave Mujica', '오리지널', (25, 18, 11, 6), 'ふたつの月 ~Deep Into The Forest~', '두개의 달 ~Deep Into The Forest~'),
                (101019, 'MyGO!!!!!', '오리지널', (24, 17, 13, 7), '世点彩', '세피아'),
                (301018, '무겐다이 뮤타입', '오리지널', (25, 16, 12, 7), 'KEEP ON', 'KEEP ON'),
                (402006, 'millsage', '커버', (26, 18, 13, 8), 'ドラマツルギー', '드라마트루기'),
                (302006, '무겐다이 뮤타입', '커버', (24, 18, 13, 8), 'ずうっといっしょ！', '쭈욱 함께!'),
                (501006, '일가 Dumb Rock!', '오리지널', (26, 19, 13, 8), 'ライド・オン・プライド！', '라이드 온 프라이드')]:
            with self.subTest(song_id=song_id):
                song = songs[song_id]
                self.assertEqual((song['band'], song['category'], tuple(song['levels'].values()), song['original']),
                                 (band, category, levels, original))
                if translated: self.assertEqual(song['translated'], translated)

    def test_rejects_malformed_ids_titles_and_classification(self):
        for changes in [
            {'J': 'javascript:alert(1)'}, {'J': 'https://youtube.com.example.com/watch'},
            {'A': 1001}, {'A': 101000}, {'A': 1010001}, {'A': 103001},
            {'A': 103001, 'E': None}, {'A': 201999}, {'E': '커버'}, {'E': None},
            {'D': ''}, {'D': 'Ave Mujica'}, {'A': 601002},
            {'B': None}, {'B': '  '}, {'C': 5},
            {'F': 51}, {'F': 1.5}, {'I': None}]:
            with self.subTest(changes=changes):
                workbook = deepcopy(self.workbook)
                workbook['Songs'][1].update(changes)
                with self.assertRaises(ValueError):
                    build_catalog(workbook)

    def test_duplicate_ids_old_header_and_strings_sheet_are_rejected(self):
        workbook = deepcopy(self.workbook)
        workbook['Songs'].append(deepcopy(workbook['Songs'][1]))
        with self.assertRaises(ValueError):
            build_catalog(workbook)
        workbook = deepcopy(self.workbook)
        workbook['Songs'][0]['B'] = '곡 이름 index'
        with self.assertRaises(ValueError):
            build_catalog(workbook)
        workbook = deepcopy(self.workbook)
        workbook['Strings'] = [{'A': 'index', 'B': '원문', 'C': '번역명'}]
        with self.assertRaisesRegex(ValueError, 'Strings sheet'):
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
