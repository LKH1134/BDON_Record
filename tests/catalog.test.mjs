import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFile } from 'node:fs/promises';

const catalog = JSON.parse(await readFile(new URL('../data/catalog.json',import.meta.url),'utf8'));

test('six-digit IDs group all songs by band and original/cover with titles stored on each song', () => {
  const groups = new Map([[101,22],[102,8],[201,21],[202,7],[301,18],[302,7],[401,6],[402,6],[501,6],[502,7],[601,1]]);
  const bands = {10:'MyGO!!!!!',20:'Ave Mujica',30:'무겐다이 뮤타입',40:'millsage',50:'일가 Dumb Rock!',60:'CRYCHIC'};
  assert.equal(new Set(catalog.songs.map(s=>s.id)).size,109);
  assert.deepEqual(Object.keys(catalog),['source','generatedAt','songs']);
  for (const song of catalog.songs) {
    const { youtubeUrl, ...fields } = song;
    assert.deepEqual(Object.keys(fields),['id','original','translated','band','category','levels']);
    const searchTitle = song.id === 101007 ? '春日影(MyGO!!!!! ver.)' : song.original;
    assert.equal(youtubeUrl, 'https://www.youtube.com/results?search_query=' + searchTitle + ' アワーノーツ');
    assert.ok(song.original.trim());
    assert.ok(song.translated===null || song.translated.trim());
  }
  assert.equal(catalog.songs.filter(s=>s.category==='오리지널').length,74);
  assert.equal(catalog.songs.filter(s=>s.category==='커버').length,35);
  for (const [prefix,count] of groups) {
    const songs = catalog.songs.filter(s=>Math.floor(s.id/1000)===prefix);
    assert.deepEqual(songs.map(s=>s.id),Array.from({length:count},(_,i)=>prefix*1000+i+1));
    for (const song of songs) {
      assert.equal(song.category, prefix%10===1?'오리지널':'커버');
      assert.equal(song.band,bands[Math.floor(prefix/10)]);
    }
  }
  const names = new Map(catalog.songs.map(s=>[s.id,s.original]));
  for (const [id,original] of [[101001,'迷星叫'],[201001,'Ave Mujica'],[202006,'Abracadabra'],[102007,'ノンブレス・オブリージュ'],
      [202007,'怪物'],[502006,'ハレ晴レユカイ'],[301018,'KEEP ON'],[101020,'回層浮'],[401006,'反照は背理'],[402006,'ドラマツルギー'],
      [302006,'ずうっといっしょ！'],[501006,'ライド・オン・プライド！'],[101007,'春日影'],[601001,'春日影']])
    assert.equal(names.get(id),original);
});

test('Python importer enforces workbook schema, category, IDs, references and difficulty bounds', () => {
  execFileSync('python',['-X','utf8','tests/import_data_test.py'],{cwd:new URL('../',import.meta.url),stdio:'pipe'});
  const data = JSON.parse(execFileSync('python',['-X','utf8','-c',
    'import json; from scripts.import_data import ROOT, read_workbook, build_catalog; print(json.dumps(build_catalog(read_workbook(ROOT / "Data.xlsx"))))'],
    {cwd:new URL('../',import.meta.url),encoding:'utf8'}));
  assert.deepEqual(data.songs,catalog.songs);
});
