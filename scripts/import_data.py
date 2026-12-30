"""Read the current workbook, preserving numeric song IDs. No packages needed."""
from pathlib import Path
from datetime import datetime, timezone
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
REL = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
BAND_CODES = {'MyGO!!!!!': 10, 'Ave Mujica': 20, '무겐다이 뮤타입': 30,
              'millsage': 40, '일가 Dumb Rock!': 50}
CATEGORIES = {1: '오리지널', 2: '커버'}

def read_workbook(path):
    with zipfile.ZipFile(path) as archive:
        shared = []
        if 'xl/sharedStrings.xml' in archive.namelist():
            shared = [''.join(e.itertext()) for e in ET.fromstring(archive.read('xl/sharedStrings.xml')).findall('s:si', NS)]
        rels = {r.get('Id'): r.get('Target') for r in ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))}
        result = {}
        for sheet in ET.fromstring(archive.read('xl/workbook.xml')).findall('s:sheets/s:sheet', NS):
            target = rels[sheet.get(REL)]
            target = target.lstrip('/') if target.startswith('/') else 'xl/' + target
            rows = []
            for row in ET.fromstring(archive.read(target)).findall('s:sheetData/s:row', NS):
                cells = {}
                for cell in row.findall('s:c', NS):
                    column = re.match(r'[A-Z]+', cell.get('r'))[0]
                    value = cell.find('s:v', NS)
                    text = value.text if value is not None else None
                    kind = cell.get('t')
                    if kind == 's': text = shared[int(text)]
                    elif kind == 'inlineStr': text = ''.join(cell.find('s:is', NS).itertext())
                    elif kind not in ('str', 'e', 'b') and text is not None:
                        text = float(text)
                        if text.is_integer(): text = int(text)
                    if cell.find('s:f', NS) is not None and text is None:
                        raise ValueError('Formula without cached value: ' + cell.get('r'))
                    cells[column] = text
                rows.append(cells)
            result[sheet.get('name')] = rows
        return result

SONG_COLUMNS = ['index', '원문', '번역명', '밴드', '곡 분류', 'Expert', 'Hard', 'Normal', 'Easy', 'YoutubeURL']

def build_catalog(workbook):
    if 'Strings' in workbook:
        raise ValueError('Strings sheet is no longer used; put 원문/번역명 in Songs')
    if [workbook['Songs'][0].get(column) for column in 'ABCDEFGHIJ'] != SONG_COLUMNS:
        raise ValueError('Songs columns must be: ' + ', '.join(SONG_COLUMNS))
    songs = []
    song_ids = set()
    for row in workbook['Songs'][1:]:
        if row.get('A') is None: continue
        key, original, translated = row['A'], row.get('B'), row.get('C')
        if not isinstance(key, int) or key in song_ids:
            raise ValueError('Invalid or duplicate song ID: ' + str(key))
        if not isinstance(original, str) or not original.strip():
            raise ValueError('Missing original title: ' + str(key))
        if translated is not None and not isinstance(translated, str):
            raise ValueError('Invalid translated title: ' + str(key))
        category = row.get('E')
        if (not 100000 <= key <= 999999 or key % 1000 == 0 or category not in CATEGORIES.values()
                or CATEGORIES.get(key // 1000 % 10) != category):
            raise ValueError('Song ID/category mismatch: ' + str(key))
        levels = {name: row.get(column) for name, column in [('expert','F'),('hard','G'),('normal','H'),('easy','I')]}
        if any(not isinstance(level, int) or not 1 <= level <= 50 for level in levels.values()):
            raise ValueError('Invalid difficulty: ' + str(key))
        band = row.get('D')
        if not isinstance(band, str) or not band.strip():
            raise ValueError('Missing band: ' + str(key))
        if key // 10000 != BAND_CODES.get(band, 60):
            raise ValueError('Song ID/band mismatch: ' + str(key))
        song_ids.add(key)
        song = {'id': key, 'original': original, 'translated': (translated or '').strip() or None,
                'band': band, 'category': category, 'levels': levels}
        url = row.get('J')
        if url is not None and not isinstance(url, str):
            raise ValueError('Invalid YoutubeURL: ' + str(key))
        if url and url.strip():
            if not re.match(r'https://(?:(?:www\.|m\.|music\.)?youtube\.com|youtu\.be)/', url.strip(), re.I):
                raise ValueError('Invalid YoutubeURL: ' + str(key))
            song['youtubeUrl'] = url.strip()
        songs.append(song)
    if not songs: raise ValueError('Workbook contains no songs')
    return {'source': 'Data.xlsx', 'generatedAt': datetime.now(timezone.utc).isoformat(),
            'songs': sorted(songs, key=lambda song: song['id'])}

def main():
    data = build_catalog(read_workbook(ROOT / 'Data.xlsx'))
    output = ROOT / 'data' / 'catalog.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Imported {len(data["songs"])} songs from Data.xlsx.')

if __name__ == '__main__':
    try: main()
    except Exception as error:
        print(f'Import failed: {error}', file=sys.stderr)
        sys.exit(1)
