# 개발 및 운영 인계

## 2026-12-31 신곡 4곡과 YouTube 검색 링크 (최신)

신곡 4곡을 포함한 108곡에 `Songs.YoutubeURL`을 채웠습니다. `scripts/import_data.py`는 J열의 HTTPS YouTube 주소를 검사하고 빈 값이면 `youtubeUrl` 필드를 생략합니다. `public/app.js`의 `youtubeLink()`는 주소가 있을 때만 AP 오른쪽에 새 탭 링크를 만듭니다(`noopener noreferrer`).

`tests/catalog.test.mjs`와 `tests/editor.test.mjs`에서 검색어와 링크 동작을 검증합니다. 기본 검색어는 `원문 アワーノーツ`입니다. 같은 제목의 두 곡을 구분하기 위해 MyGO!!!!!(`101007`)만 `春日影(MyGO!!!!! ver.) アワーノーツ`로 검색합니다. CRYCHIC(`601001`)은 `春日影 アワーノーツ`를 유지합니다. 전체 테스트 61개와 Workers dry-run이 통과했습니다.

## 2026-12-24 신곡 2곡 갱신

무겐다이 뮤타입 커버 「ずうっといっしょ！ / 쭈욱 함께!」(`302006`, Expert / Hard / Normal / Easy `24 / 18 / 13 / 8`)와 일가 Dumb Rock! 오리지널 「ライド・オン・プライド！ / 라이드 온 프라이드」(`501006`, `26 / 19 / 13 / 8`)를 추가했습니다. 현재 104곡·416차트, 오리지널 72곡·커버 32곡입니다.

- 데이터·테스트: `Data.xlsx`의 `Songs`·`Info`를 갱신하고(편집 전 원본 `.local/patch-261224/Data-before.xlsx`), `npm run sync-data`로 `data/catalog.json`을 재생성했습니다. `tests/catalog.test.mjs`, `tests/import_data_test.py`, `tests/maintenance.test.mjs`, `tests/server.test.mjs`, `tests/worker.test.mjs`의 곡 수 기대값(104곡, `302`·`501` 각 6곡, 오리지널 72곡·커버 32곡)과 신곡 검증 항목을 갱신했습니다. UI·API·레이팅 코드와 DB 스키마는 변경하지 않았습니다.
- 검증·배포: 데이터 커밋 `c8fa6cb` 단계에서 전체 테스트 60개·importer 테스트 4개·Workers dry-run을 통과했고, Workers 운영(버전 `11feeb46-43ab-477e-9cab-699bcf5d0a4f`)과 [Pages 배포](https://github.com/LKH1134/BDON_Record/actions/runs/51608127069)에서 양쪽 공개 카탈로그 104곡 로컬 일치를 확인했습니다. 화면 수동 확인·운영 기록 편집·DB migration은 수행하지 않았습니다.
- 마무리: 이번 인계 문서 갱신에서는 앞선 데이터 배포 단계의 검증 결과를 인용하며 테스트 재실행·Workers 재배포·DB migration을 하지 않습니다.

## 2026-12-08 모바일 화면 보정·맨 위로 이동 버튼

보석·레벨 배지 배포 뒤 모바일 기능·화면을 점검하고, 긴 세로 스크롤을 줄이기 위해 맨 위로 이동 버튼을 추가했습니다.

- 모바일 보정(`7a80974`): 760px 이하 편집 바의 저장 상태 문구 폭, 레이팅 상세 버튼(높이 34px)·배너 로그인 버튼(36px) 터치 영역, 420px 이하 통계 카드 영문 보조 라벨 숨김, 400px 이하 레이팅·레벨·체크 열과 로고 축소(곡명 열 54px → 92px), 표 머리글 줄바꿈 방지. 레이팅 안내 문구 띄어쓰기와 `theme-color`(`#16226a`)도 고쳤습니다.
- 맨 위로 이동 버튼(`3001762`): `public/index.html`의 `#back-to-top`, `public/app.js`의 스크롤 처리, `public/styles.css`의 `.back-to-top`입니다. 600px 넘게 내리면 우하단에 나타나고, 누르면 부드럽게 맨 위로 이동한 뒤 숨습니다. PC는 56px(우하단 24px), 760px 이하는 48px(오른쪽 14px·아래 16px)이며 safe-area를 피하고 토스트는 버튼 위로 올립니다. Chromium은 부드러운 스크롤 도중 포커스가 바뀌면 스크롤을 멈추므로 `scrollend`(대체 1초 타이머) 뒤에 상단 로고로 포커스를 옮깁니다. 애니메이션 줄이기 설정에서는 즉시 이동합니다.
- 검증: `test`에서 로컬 임시 DB로 375×812·320px·가로 모드의 탭·검색·필터·정렬·로그인·회원가입·편집·저장·레이팅 상세를 확인했고, 버튼은 1440×900과 375×812에서 표시·이동·숨김·포커스를 확인했습니다. 전체 테스트 60개를 통과했습니다. 실제 휴대폰·iOS Safari는 확인하지 않았습니다.
- 병합·배포: `ce7272e`로 `main`에 병합(`--no-ff`)하고 병합본에서 전체 테스트 60개·Workers dry-run을 통과했습니다. Workers 운영 버전은 `cb6909a7-ae43-44bb-9e6b-7d4613c7f058`이며 운영 `/`·`app.js`·`styles.css`에 버튼 코드가 들어 있습니다. 운영 `/`·`/api/me`·`/api/catalog` 200, 비로그인 `/api/records` 401입니다. GitHub Pages의 `/`·`app.js`에도 반영된 것을 확인했습니다. DB migration·운영 기록 편집은 하지 않았습니다.
- 정리: 로컬 미리보기용 `.claude/launch.json`과 임시 DB `.local/ui-preview.sqlite*`는 삭제했고 실제 Node 사용자 DB `.local/bdon.sqlite`는 그대로입니다.

## 2026-12-08 보석 클리어 마크·레벨 배지 색상

같은 날 테마 배포 뒤 사용자가 준 인게임 캡처를 기준으로 기록 표식과 레벨 칸을 더 맞췄습니다.

- 기록 체크칸: 마름모 대신 네 꼭짓점 보석 모양입니다. 미기록은 남색, 클리어는 하늘색, 풀콤보는 분홍(테마 첫 배포의 금색에서 변경), 올퍼펙트는 하늘색·보라·분홍 무지개빛이며 체크하면 빛이 납니다. 통계 카드의 상태 점도 같은 보석 모양입니다. 로그인 전 빈 보석도 흐리지 않게 보입니다.
- 레벨 칸: `public/app.js`가 `.level-badge`에 `data-difficulty`를 붙이고, 색을 선택한 난이도 탭과 맞춥니다(EASY 파랑, NORMAL 초록, HARD 머스터드 금색, EXPERT 주황빨강). 이전에는 모든 난이도가 빨간색이었습니다.
- 검증: `test`(`512f0e3`, `c0af5a4`)에서 로컬 임시 DB로 세 상태의 보석과 네 난이도의 배지·탭 색 일치를 확인했습니다. 전체 테스트 60개·Pages 빌드를 통과했습니다. 모바일 크기와 실제 휴대폰은 확인하지 않았습니다.
- 병합·배포: `18cfbb3`로 `main`에 병합(`--no-ff`)하고 병합본에서 전체 테스트 60개·Workers dry-run을 통과했습니다. Workers 운영 버전은 `1b73d8ce-2f7f-4732-a65c-cf8f27cf5db4`이며 운영 `styles.css`·`app.js`·`/`가 빌드와 일치합니다(배포 직후 엣지 캐시로 잠시 이전 파일이 보였다가 갱신). 운영 `/`·`/api/me`·`/api/catalog` 200, 비로그인 `/api/records` 401입니다. DB migration·운영 기록 편집은 하지 않았습니다.

## 2026-12-08 인게임 UI 톤 테마

사용자가 첨부한 인게임 UI 캡처의 톤앤매너를 페이지에 적용했습니다. 게임 그림·캐릭터 이미지는 쓰지 않고 색감과 버튼·패널 모양만 참고했습니다.

- 화면: 인디고 무대 조명 배경, 반투명 블루 패널, 알약형 버튼, 하늘색 저장·확인 버튼, 빨간 `Lv.` 레벨 배지(모바일은 숫자만), 마름모 기록 체크칸(클리어 하늘색·풀콤보 금색·올퍼펙트 분홍·보라·하늘색 그라데이션), 밴드명 앞 `Band` 표시를 적용했습니다.
- 난이도 탭: 밝은 바탕에 선택 색을 EASY 파랑, NORMAL 초록, HARD 머스터드 금색, EXPERT 주황빨강으로 구분합니다. HARD는 사용자가 준 곡 상세 캡처를 기준으로 맞췄습니다.
- 범위: `public/styles.css` 끝의 테마 블록과 `public/index.html`의 `theme-color`만 바꿨습니다. 화면 구조·`app.js`·레이팅·API·DB는 그대로이며 제목 `기록 저장소`, 흰 로고 액자와 블루 테두리, 레이팅 위치를 유지합니다.
- 검증: `test`(`db3ab52`, `9764c2c`)에서 로컬 Node 서버와 임시 DB로 PC·모바일 화면, 테스트 계정의 클리어·풀콤보·올퍼펙트 체크·저장, 레이팅 상세 팝업을 확인했습니다. 콘솔 오류는 없었습니다. 전체 테스트 60개·Pages 빌드·Workers dry-run을 통과했습니다.
- 병합·배포: `test`를 `a9cae8e`로 `main`에 병합(`--no-ff`)하고 병합본에서 전체 테스트 60개·Workers dry-run을 다시 통과했습니다. Workers 운영 버전은 `bb83eca1-1519-4aa5-a874-77bab3a41767`이며 변경 자산 2개를 올렸습니다. 운영 `styles.css`·`app.js`와 `/`가 로컬 빌드와 일치하고(줄바꿈 정규화) 운영 `/`·`/api/me`·`/api/catalog` 200, 비로그인 `/api/records` 401입니다. Pages의 `styles.css`도 새 테마와 일치합니다. 실제 휴대폰·다른 브라우저 확인, 운영 기록 편집, DB migration은 하지 않았습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-12-07 곡 이름을 Songs에 통합

사용자 요청으로 Strings 시트를 없애고 곡 이름을 Songs에 바로 넣었습니다. Songs는 `index / 원문 / 번역명 / 밴드 / 곡 분류 / Expert / Hard / Normal / Easy` 9열이며, 한 행에서 곡 ID와 곡명을 함께 봅니다. 기존 100곡의 원문·번역명·밴드·분류·레벨은 바뀌지 않았습니다. Info의 Strings 규칙 행은 `곡 이름 | Songs의 원문·번역명 열 | 번역명이 비어 있으면 원문 표시`로 바꿨습니다. 같은 날 먼저 `test`에 올린 `67af875`(Strings index를 곡 ID로 통일)는 이 작업의 중간 단계입니다.

- 카탈로그: `songs`가 `{ id, original, translated, band, category, levels }`이고 `strings` 배열과 `nameId`는 없습니다.
- importer: 9열 헤더, 비어 있지 않은 원문, ID·밴드·분류·레벨을 검사합니다. 번역명이 비면 `null`입니다. 예전 헤더나 `Strings` 시트가 남아 있으면 거부합니다.
- 화면: `public/app.js`가 곡 객체의 `original`·`translated`를 바로 씁니다. API·D1 기록은 원래 곡 ID만 써서 DB migration은 필요 없습니다.
- 테스트: 과거 ID 이전 테스트는 `migrations/0002_song_ids.sql`의 대응표 92개를 직접 읽습니다. 원문이 같은 「春日影」(`101007` MyGO!!!!!, `601001` CRYCHIC)은 곡 ID로 구분합니다.
- 검증: 전체 테스트 60개(importer 4개 포함), Workers dry-run, Pages 빌드를 통과했습니다. 로컬 Pages 미리보기에서 100곡 이름 표시와 `드라마`·`ドラマ`·`春日影` 검색을 확인했습니다. 로그인·기록 편집 화면은 수동으로 확인하지 않았습니다(jsdom 테스트로만 검증).
- 병합·배포: `test`를 `8d0b17b`로 `main`에 병합(`--no-ff`)하고 병합본에서 전체 테스트 60개·Workers dry-run을 다시 통과했습니다. Workers 운영 버전은 `d10ee1b0-d2ed-4154-991a-45818a38216d`이며 `8d0b17b`의 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/47824629559)도 성공했습니다. 운영 `/api/catalog`·`/catalog.json`·`app.js`와 Pages `catalog.json`·`app.js`가 로컬과 일치합니다(카탈로그는 생성 시각, JS는 줄바꿈 정규화). 운영 `/`·`/api/me` 200, 비로그인 `/api/records` 401, 운영 화면의 100곡 이름 표시와 `ドラマ` 검색을 확인했습니다. DB migration·운영 기록 편집·로그인 UI 수동 검증은 하지 않았습니다. 문서 커밋 후 `test`를 `main`으로 fast-forward 동기화하며 최종 체크아웃은 `main`입니다.
- 이후 신곡 규칙: 정식 곡 ID를 정하고 Songs에 원문·번역명을 포함한 한 줄만 추가합니다. 별도의 문자열 ID는 없습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-12-07 드라마트루기 신곡

2026-12-07: millsage 커버 「ドラマツルギー / 드라마트루기」를 정식 ID `402006`(임시 `992001`)·문자열 `2100`, Expert / Hard / Normal / Easy `26 / 18 / 13 / 8`로 추가했습니다. 현재 100곡·100개 문자열·400차트, 오리지널 69곡·커버 31곡입니다. 기존 99곡·문자열과 레이팅 계산은 그대로입니다. Songs를 ID 오름차순으로 정렬하고 Info의 millsage 커버 범위(`402001~402006`)와 곡 수를 갱신했습니다. 입력 원본은 `.local/patch-261207/Data-user-input.xlsx`에 보관합니다.

사용자 지시로 `test`를 거치지 않고 `main`에서 작업했습니다. 전체 테스트 60개, importer 테스트 4개, Workers dry-run을 통과한 뒤 데이터 커밋 `4da45b1`을 `main`에 푸시하고 Workers를 배포했습니다. 운영 버전은 `64b6704f-113a-4398-a520-93735d86a938`입니다. 운영 `/api/catalog`·`/catalog.json`과 [Pages](https://github.com/LKH1134/BDON_Record/actions/runs/47822164381)의 카탈로그가 생성 시각을 빼면 로컬과 일치합니다(100곡). 운영 `/`·`/api/me`는 200, 비로그인 `/api/records`는 401입니다. 코드·이미지 자산 비교, DB migration, 운영 기록 편집, 모바일·로그인 UI 수동 검증은 하지 않았습니다.

다음 정식 ID는 millsage 커버 `402007`, Strings는 `2101`입니다. 인계 문서가 적은 `.local/patch-261130/` 입력 원본과 `.local/deploy-song-ids/` 운영 백업은 2026-12-07 현재 로컬에서 찾을 수 없습니다. 문서 커밋을 푸시한 뒤 `test`를 `main`으로 fast-forward 동기화하며 최종 체크아웃은 `main`입니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-30 신곡 갱신

2026-11-30: 신곡 두 곡을 추가했습니다. MyGO!!!!! 오리지널 「回層浮 / 회상」은 정식 ID `101020`(임시 `991001`)·문자열 `2098`, Expert / Hard / Normal / Easy `25 / 20 / 13 / 8`입니다. millsage 오리지널 「反照は背理 / Reflection Implies a Contradiction」은 정식 ID `401006`(임시 `991002`)·문자열 `2099`, `28 / 23 / 16 / 9`입니다. 현재 99곡·99개 문자열·396차트, 오리지널 69곡·커버 30곡입니다. 입력 원본에서 두 곡의 문자열은 `2097`·`2098`이었으나, 반영된 데이터는 기존 「KEEP ON」의 `2097`을 유지하고 신곡을 `2098`·`2099`로 배정했습니다. 입력 원본은 `.local/patch-261130/Data-user-input.xlsx`에 있습니다.

데이터 커밋 `0ca1ac2`는 `test`를 거치지 않고 `main`에 직접 커밋·푸시됐습니다. Workers 운영 버전은 `31659ae6-73b1-45f9-95f4-94c043c1fde2`(2026-11-30 08:24 KST 배포, 1분 전 버전 `86600a29-5fb5-4b45-b60a-7696ff773307` 이후 재배포)이며 `0ca1ac2`의 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/46322738740)도 성공했습니다. 당일 테스트·dry-run 실행 결과와 인계 문서 갱신은 기록되지 않았습니다.

### 2026-12-07 인계 갱신

11-30 작업이 인계 문서에 빠져 있어 문서만 갱신했습니다. 오늘 `main`(`0ca1ac2`)에서 전체 테스트 60개, importer 테스트 4개, Workers dry-run을 다시 실행해 모두 통과했습니다. 운영 Workers와 Pages의 카탈로그는 생성 시각을 빼면 로컬과 일치합니다(99곡). 운영 `/`·`/api/me`는 200, 비로그인 `/api/records`는 401입니다. 코드·이미지 자산 비교, DB migration, Workers 재배포, 운영 기록 편집, 모바일·로그인 UI 수동 검증은 하지 않았습니다. 문서 커밋을 푸시한 뒤 `test`를 `main`으로 fast-forward 동기화하며 최종 체크아웃은 `main`입니다.

2026-12-07 `4da45b1`에서 테스트 기대값을 100곡·커버 31곡, millsage 커버 6곡, 문자열 대응 `2100→402006`으로 갱신했습니다. 아래는 11-30 당시 기록입니다. 테스트 기대값은 `0ca1ac2`에서 99곡·오리지널 69곡, MyGO!!!!! 오리지널 20곡·millsage 오리지널 6곡, 문자열 대응 `2098→101020`·`2099→401006`으로 갱신됐습니다. UI·API·레이팅 코드는 바뀌지 않았습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-19 신곡 갱신

무겐다이 뮤타입 오리지널 「KEEP ON」을 정식 ID `301018`(임시 `991001`)·문자열 `2097`, Expert / Hard / Normal / Easy `25 / 16 / 12 / 7`로 추가했습니다. 현재 97곡·97개 문자열·388차트, 오리지널 67곡·커버 30곡입니다. 기존 96곡과 입력 원본의 Strings 전체를 보존했습니다.

`test`에서 전체 테스트 60개와 Workers dry-run을 통과한 후 데이터 커밋 `9de4851`을 `main`에 fast-forward 반영·푸시했습니다. Workers 운영 버전은 `7fbb7894-73cd-4a80-869c-9046ca17fec9`이며 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/44542760027)도 성공했습니다. 양쪽 공개 카탈로그 전체와 코드·이미지 10개가 로컬과 일치합니다. 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401을 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

엑셀/JSON 일치, 기존 96곡과 Strings 보존 및 엑셀 변경 범위 렌더를 확인했습니다. 전체 일괄 저장 대상은 388차트이며 UI·API·레이팅 코드는 유지합니다. 첫 테스트는 샌드박스 로컬 연결 제한과 테스트 기대값 갱신 오류로 실패했고, 기대값 수정 후 제한 밖 재실행에서 60개 모두 통과했습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-12 신곡 갱신

2026-11-12: MyGO!!!!! 오리지널 「世点彩 / 세피아」를 정식 ID `101019`(임시 `991001`)·문자열 `2096`, Expert / Hard / Normal / Easy `24 / 17 / 13 / 7`로 추가했습니다. 현재 96곡·96개 문자열·384차트, 오리지널 66곡·커버 30곡입니다. 기존 95곡·문자열과 레이팅 계산을 보존했습니다.

`test`에서 전체 테스트 60개와 Workers dry-run을 통과한 뒤 데이터 커밋 `af223b1`을 `main`에 fast-forward로 반영·푸시했습니다. Workers 운영 버전은 `790117f7-df2e-4091-b8b3-0fa02b351abf`입니다. [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/43234846945)도 성공했습니다. 양쪽 공개 카탈로그 전체·코드/이미지 10개의 로컬 일치와 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401을 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

엑셀 입력값·Strings 전체와 기존 95곡 보존, 엑셀/JSON 일치 및 변경 범위 렌더를 확인했습니다. 현재 전체 일괄 저장 대상은 384차트입니다. UI·API·레이팅 코드는 변경하지 않았습니다.

### 2026-11-12 개발 인계 마무리

현재 96곡·384차트와 기존 UI·API·차트별 상위 50개 레이팅 동작을 유지합니다. 엑셀 임시 원본과 공개 자산 검증 자료는 Git 제외 폴더 `.local/patch-261112/`에 있습니다. `af223b1`의 데이터와 `6a772fc`의 결과 인계를 반영했으며 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/43235808484)가 성공했습니다. 오늘 앞서 전체 테스트 60개·Workers dry-run과 양쪽 공개 자산을 검증했으며 문서 마무리에서는 이를 반복하지 않습니다. 실제 모바일·로그인 UI 수동 검증은 새로 수행하지 않았습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-10 신곡 갱신

2026-11-10: Ave Mujica 오리지널 「ふたつの月 ~Deep Into The Forest~ / 두개의 달 ~Deep Into The Forest~」를 정식 ID `201019`(임시 `991001`)·문자열 `2095`, 레벨 `25 / 18 / 11 / 6`으로 추가했습니다. 현재 95곡·95개 문자열·380차트, 오리지널 65곡·커버 30곡입니다. 기존 94곡·문자열과 레이팅 계산은 보존했습니다.

전체 테스트 60개·Workers dry-run 통과 후 `main`의 데이터 커밋 `99a911f`를 Workers 운영에 배포했습니다. 버전은 `081663dd-588c-4d37-b267-d73de47b17ea`입니다. 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401과 카탈로그 및 코드·이미지 10개의 로컬 일치를 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

### 2026-11-10 개발 마무리

신곡 데이터 `99a911f`와 배포 인계 `4f2af46`을 `main`에 반영하고 `test`를 fast-forward로 동기화했습니다. 엑셀 입력값·기존 94곡·문자열 보존과 엑셀/JSON 일치, Info 범위·곡 수, Songs 정렬을 확인했습니다. 엑셀 원본 서식·메타데이터와 Strings 시트를 보존하고 수정 범위를 렌더로 확인했습니다. 현재 일괄 저장 대상은 380차트입니다. 오늘 전체 테스트 60개·Workers dry-run은 앞선 데이터 배포 단계의 결과이며 마무리 문서 변경 후 반복하지 않습니다. [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/42809122868)와 양쪽 공개 자산 확인 결과는 [HANDOFF](../HANDOFF.md)를 참고합니다. 실제 모바일·로그인 UI를 새로 수동 검증하지 않았습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

당시 패치 (2026-11-02): 신곡 `502006`·문자열 `2094` 추가로 94곡·376차트입니다. `getRatingBreakdown()`은 같은 곡의 여러 난이도를 각각 후보로 하여 상위 50개 차트를 합산합니다. 전체 테스트 60개와 Workers dry-run을 통과했습니다. 패치를 `b1cef7d`로 `main`에 병합하고 Workers·Pages 배포를 완료했습니다. 양쪽 공개 자산·카탈로그 일치를 확인했으며 상세 배포 결과는 [HANDOFF](../HANDOFF.md)를 기준으로 합니다. 아래 과거 검증 기록은 해당 날짜·작업 당시 결과입니다.


갱신일: 2026-11-02. 루트의 중복 이미지·완료된 개편 초안을 정리하고 전체 테스트 58개·Workers dry-run을 통과한 뒤 운영 배포했습니다. 실제 로고는 `public/band-logos/`에서 관리하며 `images/`는 삭제했습니다. 94곡·376차트, 6자리 곡 ID·분류, Info 시트와 레이팅 계수 2.0 / 2.1 / 2.2는 유지합니다. 시작 안내는 [다음 작업 메모](NEXT_STEPS.md), 날짜별 검증·배포 범위는 [HANDOFF](../HANDOFF.md)를 참고합니다.

## 2026-11-02 마무리 기준

정리 커밋 `983414f`와 결과 인계 `3599326`을 반영하고 `main`·`test`와 양쪽 원격을 fast-forward로 동기화했습니다. `3599326`의 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/41389448869)가 성공했고 GitHub README 반영도 확인했습니다. 다음 작업 시작 시 브랜치 상태를 다시 확인합니다.

오늘 전체 테스트 58개와 Workers dry-run, 운영·Pages 공개 자산 비교를 완료했습니다. 운영 사용자 기록 편집·모바일·로그인 UI 수동 확인은 새로 하지 않았습니다. 이번 마무리 문서 수정에는 추가 로컬 전체 테스트·Workers 배포·DB migration을 실행하지 않습니다. 로고 원본은 `public/band-logos/`를 사용하며 삭제한 `images/`를 복원할 필요가 없습니다.

## 구성과 편집 위치

기존 로컬 버전은 외부 npm 패키지 없이 HTML/CSS/JavaScript, Node.js HTTP 서버 및 내장 SQLite를 사용합니다. 엑셀 변환에는 Python 표준 라이브러리만 사용합니다. 개발·검증에는 lockfile로 고정한 Wrangler·Miniflare·esbuild·jsdom을 사용하며 Node.js 24.15 이상에서 `npm ci`로 설치합니다. Python 3은 엑셀 변환과 전체 테스트의 importer 검증에 필요합니다.

| 파일 | 역할 |
| --- | --- |
| `AGENTS.md` | 새 작업·새 세션 시작 시 HANDOFF·다음 작업 메모를 읽고 안내하는 규칙 |
| `docs/NEXT_STEPS.md` | 앨범 재킷 검토·레이팅 직관성 패치의 구현·반영 상태와 검증 항목 |
| `public/index.html` | 화면 구조, 문구, 요약 카드·필터·표·로그인 모달 |
| `public/styles.css` | 색상, 배치, 반응형 화면, 기록 체크박스 |
| `public/app.js` | API 호출, 로그인 상태, 필터·정렬·화면 렌더링·편집 모드와 일괄 저장 |
| `shared/record-changes.mjs` | 일괄 변경 검증 및 Node·D1 공통 JSON SQL |
| `public/rating.js` | 난이도별 레이팅, 차트별 상위 50개 내역과 계정 합계 계산 |
| `server/app.mjs` | HTTP 라우팅, 인증, 입력 검증, DB 스키마와 기록 저장 |
| `server/index.mjs` | 서버 시작, 환경변수, 종료 처리 |
| `scripts/import_data.py` | `Data.xlsx` → `data/catalog.json` 변환 |
| `docs/SONG_IDS.md` | 6자리 ID·Info·분류·기록 이전 규칙 |
| `scripts/migrate-song-ids.mjs` | 명시적 SQLite ID 이전, 읽기 전용 미리보기·백업 |
| `scripts/build-pages.mjs` | 공개 자산만 포함한 Pages 정적 미리보기 빌드 |
| `.github/workflows/pages.yml` | `main` 푸시 시 검증·빌드·Pages 배포 |
| `tests/pages.test.mjs` | 배포 자산 범위·하위 경로·로컬 모드 유지 검증 |
| `tests/server.test.mjs` | 임시 DB와 로컬 HTTP 서버를 사용하는 통합 검증 |
| `tests/rating.test.mjs` | 개별 난이도·다중 난이도 포함·상위 50개 차트 레이팅 검증 |
| `start.ps1` | 실행 환경 탐색, 엑셀 변환, 서버 시작 |
| `worker/index.mjs` | Workers HTTP API, D1 저장, HTTPS 세션, 만료 자료 정리 Cron |
| `wrangler.jsonc` | Workers·D1·정적 자산·Cron 연결 설정 |
| `migrations/0001_accounts.sql` | 새 D1용 계정·세션·기록·로그인 제한 테이블 |
| `migrations/0002_song_ids.sql` | 기존 92곡 ID 대응표와 records 단일 UPDATE |
| `scripts/build-worker.mjs` | CLOUD MODE 화면을 `dist-worker/`에 준비 |
| `tests/worker.test.mjs` | 실제 Workers 런타임·임시 D1 통합 검증 |
| `tests/editor.test.mjs` | 프런트엔드 jsdom 편집·취소·일괄 저장·실패 복구 검증 |
| `tests/batch-contract.mjs` | Node·D1 공통 일괄 저장 계약과 원자성 검증 |
| `tests/catalog.test.mjs`, `tests/import_data_test.py` | 곡·분류·참조·엑셀/JSON 일치와 입력 검증 |
| `tests/song-migration.test.mjs`, `tests/song-migration-contract.mjs` | SQLite·D1 기록 보존·재실행·충돌 롤백 |
| `tests/maintenance.test.mjs` | 점검 중 기록 차단·카탈로그 유지 |

`index.html`을 파일로 직접 여는 방식이 아니라 서버를 실행해 접속해야 계정·기록 API가 동작합니다. 정적 파일 추가 시 로컬 서버와 배포 빌드의 허용 목록을 함께 점검합니다. 아래 아이콘 교체 인계를 참고합니다.

## 현재 테마

`public/styles.css`의 `:root`에서 네이비·블루 팔레트를 관리합니다. 배경 `--bg: #0c1424`, 패널 `--surface: #14233b`, 강조 글자 `--accent: #8fb8ee`, 버튼 바탕 `--accent-solid: #315c96`, 버튼 hover `--accent-hover: #3e70b0`, 버튼 글자 `--on-accent: #f4f8ff`입니다. 글자 강조와 버튼 배경의 변수를 구분해 어두운 버튼에서 글자가 묻히지 않게 합니다. AP는 `#9daef5`, FC는 라벤더, 클리어는 하늘색입니다. HTML의 theme-color와 favicon도 블루로 맞춰져 있습니다.

<a name="다음-ui-작업-곡-앞-아이콘-교체"></a>

## 곡 앞 밴드 로고

사용자가 제공한 5개 밴드 로고와 기타 분류용 BanG Dream! Our Notes 로고를 악곡 목록에 적용했습니다. 제공된 WebP 파일 모두 RGBA 투명 배경이 포함되어 있어 이미지 재생성·배경 재처리 없이 원본을 그대로 복사했습니다. 웹에서 사용하는 원본은 `public/band-logos/`에 보관합니다.

| 실제 밴드명 | 로고 파일 |
| --- | --- |
| MyGO!!!!! | `public/band-logos/mygo.webp` |
| Ave Mujica | `public/band-logos/avemujica.webp` |
| 무겐다이 뮤타입 | `public/band-logos/ymmt.webp` |
| millsage | `public/band-logos/millsage.webp` |
| 일가 Dumb Rock! | `public/band-logos/dr.webp` |
| CRYCHIC (기타 분류) | `public/band-logos/bang-dream-on.webp` |

`public/app.js`의 `bandLogos`가 실제 밴드명으로 이미지 파일을 연결하고 `renderSongs()`가 상대 경로 `./band-logos/...`를 렌더링합니다. 로고 매핑은 실제 밴드명을 사용해 6자리 곡 ID 개편과 독립적으로 유지됩니다. CRYCHIC은 2026-10-29 기타 분류용 로고로 기존 CC 아이콘을 교체했으며 필터에서는 계속 기타로 분류합니다. 헤더 캐릭터 이미지 `public/brand-icon.webp`는 별도입니다.

`public/styles.css`의 `.track-art.band-logo-frame`은 흰 바탕, `--accent` 블루 2px 테두리, 둥근 모서리를 사용합니다. 데스크톱 액자는 112×56px, 모바일은 84×42px입니다. `object-fit: contain`으로 로고 전체와 비율을 보존합니다. 모바일에서는 로고를 숨기지 않고 곡명 위에 배치합니다. 기존 장식 원은 로고 액자에서 제거했습니다.

이미지 추가·교체 시 다음 위치를 함께 점검합니다.

- `public/app.js`: 밴드별 파일 매핑과 상대 경로
- `server/app.mjs`: Node 정적 경로 허용 목록과 WebP MIME
- `scripts/build-pages.mjs`: 로고 폴더·파일 허용 목록과 복사 로직. 기본 공개 파일 7개와 로고 6개, 총 13개를 빌드하며 로고 폴더 내부의 예상하지 않은 파일도 거부합니다.
- `scripts/build-worker.mjs`: Pages 빌드를 재사용하므로 같은 로고가 Workers 출력에도 포함됩니다.
- `tests/pages.test.mjs`, `tests/server.test.mjs`, `tests/worker.test.mjs`: 빌드의 로고 원본 보존, 미허용 파일 거부와 실제 HTTP 제공을 검증합니다.

PC·모바일에서 흰 바탕과 테두리, 비율 보존, 검색·필터·정렬 후 밴드 대응과 로딩을 확인합니다. 편집·저장·취소와 레이팅 상세 보기는 기존 동작을 유지합니다.

## 레이팅 상세 보기

현재 차트 점수는 `레벨 × 기록 계수`이며 계수는 클리어 2.0 / 풀콤보 2.1 / 올퍼펙트 2.2입니다. `public/rating.js`의 100분의 1 정수 가중치(200 / 210 / 220)를 공통으로 사용하므로 행별 점수·전체 합계·상세 목록에 함께 반영됩니다. 예를 들어 레벨 29 AP는 63.8, 같은 기록 50차트는 3190입니다. 레이팅 패치 자체에는 DB 변경이 없었으며 2026-10-28 곡 ID 개편은 별도로 기록 이전을 수행했습니다.

요약 레이팅 옆 `#rating-details-button`은 로그인 후 활성화되며 `#rating-dialog`를 엽니다. `public/rating.js`의 `getRatingBreakdown(songs, records)`가 `{ total, entries }`를 반환하고 메인 합계와 상세 목록이 이를 함께 사용합니다. 각 entry는 `songId`, `difficulty`, `level`, `status`, `rating`을 가집니다. 기록된 모든 곡·난이도별 차트를 후보로 점수 내림차순 최대 50개를 반환합니다. 같은 곡의 여러 난이도도 각각 포함합니다. 동점은 카탈로그 곡 순서, 같은 곡 안에서는 난이도 순서(현재 Expert 우선)를 유지합니다. 합계는 기존처럼 100분의 1 정수 점수로 계산해 합산 오차를 피합니다. `calculateRating()`은 같은 함수의 total을 반환하는 호환 함수입니다.

상세 보기는 브라우저의 전체 기록 Map으로 계산하므로 검색·밴드·기록 필터·선택 난이도와 무관하고 추가 통신이 없습니다. 기록이 없으면 빈 상태를, 50차트 미만이면 실제 반영된 차트만 보여줍니다. 편집 중에는 임시 기록으로 계산한다는 안내가 표시되며 취소·저장 후 최신 상태로 열립니다. 로그아웃 시 상세 데이터도 지웁니다. PC·모바일·가로 화면에서 목록 영역만 스크롤하고, 닫기 및 Escape로 종료하면 상세 보기 버튼으로 초점이 복귀합니다.

자동 테스트는 상위 50개 차트 경계·동점·같은 곡의 다중 난이도·미기록 제외·합계 일치, 검색·난이도 독립성, 임시 편집·취소·빈 계정과 추가 통신 없음을 검증합니다. 이 기능에 API 또는 DB migration은 추가하지 않았습니다.

## 실행 명령과 환경변수

```powershell
# 엑셀 변환 후 서버 실행. 종료는 Ctrl+C.
.\start.ps1

# Node.js 24 이상과 Python 3이 PATH에 있는 경우
npm run sync-data
npm start

# 서버 코드 변경 감지
npm run dev

# 테스트
npm test
```

기존 로컬 서버 실행에는 패키지 설치 과정이 필요하지 않습니다. 전체 테스트와 Workers 개발에는 `npm ci`를 먼저 실행합니다. `start.ps1`은 PATH의 Node.js 24 이상을 사용하며 필요할 때 현재 사용자의 Codex 번들 런타임을 찾습니다. Python도 번들 경로를 먼저 확인한 뒤 `python` 명령으로 대체합니다. Codex가 없는 환경에서는 Node.js 24 이상과 Python 3을 준비합니다.

| 환경변수 | 기본값 | 용도 |
| --- | --- | --- |
| `PORT` | `3000` | 1~65535 범위의 포트 |
| `BDON_DB_PATH` | 프로젝트의 `.local/bdon.sqlite` | 기본 DB와 분리된 개발·QA DB 경로 |

예를 들어 현재 PowerShell 세션에서 `$env:PORT = '3001'`과 `$env:BDON_DB_PATH = Join-Path $PWD '.local/dev.sqlite'`를 설정한 뒤 실행할 수 있습니다. 사용 후에는 필요에 따라 `Remove-Item Env:PORT` 및 `Remove-Item Env:BDON_DB_PATH`로 해당 세션의 설정을 해제합니다.

서버는 `127.0.0.1`에 바인딩됩니다. 카탈로그는 서버 시작 시 메모리로 읽으므로 엑셀을 변환한 다음 서버를 재시작해야 새 데이터가 반영됩니다. HTML/CSS/프런트엔드 JS 변경은 새로고침으로 확인합니다.

## 카탈로그 데이터 계약

`Data.xlsx`의 첫 행은 헤더입니다. importer가 읽는 열은 아래와 같습니다.

| 시트 | 열 | 의미 |
| --- | --- | --- |
| `Songs` | A / B / C | 곡 ID / 원문 / 번역명 |
| `Songs` | D / E | 실제 밴드명 / 곡 분류 (`오리지널` / `커버`) |
| `Songs` | F / G / H / I | Expert / Hard / Normal / Easy 레벨 |
| `Songs` | J | `YoutubeURL` (수식 사용 시 URL이 계산 결과로 저장되어야 함) |

JSON의 `songs`는 `{ id, original, translated, band, category, levels, youtubeUrl? }` 배열이며 `strings`는 없습니다(2026-12-07). `category`는 ID의 분류 자리와 일치해야 합니다. 번역명은 비어 있으면 `null`이며 UI가 원문을 대체 표시합니다. `source`는 `Data.xlsx`, `generatedAt`은 변환 시각입니다. 재변환하면 실제 데이터 변경이 없어도 `generatedAt`이 변경됩니다.

2026-12-07부터 곡 이름은 Songs 행에 함께 있습니다. 아래의 별도 문자열 ID 설명은 그 전 이력입니다. 2026-10-28 `test`에서 곡 ID를 `밴드 2자리 + 분류 1자리 + 순번 3자리`로 개편하고 `main` 병합·운영 배포·D1 기록 이전을 완료했습니다. `xx1xxx`는 오리지널, `xx2xxx`는 커버이며 새 ID를 재사용하거나 기존 순번을 다시 매기지 않습니다. Strings ID는 유지했습니다. 이전 ID의 로컬 DB는 명시적인 기록 이전이 필요하며 [ID 규칙과 이전 절차](SONG_IDS.md)를 따릅니다. 외부 서비스의 곡 ID와 같은 번호라고 가정하지 않습니다. importer는 헤더·ID·밴드·분류 일치, 중복 ID·잘못된 YouTube 주소·없는 밴드명·정수 범위를 벗어난 레벨을 거부합니다. 수식이 있다면 계산 결과 캐시가 필요하며 Python이 엑셀 수식을 다시 계산하지는 않습니다.

시트 순서는 `Info`·`Songs`이며 importer는 시트 이름으로 Songs만 읽습니다(2026-12-07 Strings 시트 삭제). Info는 안내용입니다. 현재 108곡·432차트, 오리지널 74곡·커버 34곡이며 Songs는 ID 오름차순입니다. 곡 분류는 데이터에만 추가했고 화면의 분류 컬럼·필터는 구현하지 않았습니다.

## 계정 및 기록 저장

| 테이블 | 주요 필드와 제약 |
| --- | --- |
| `users` | `id`, `username`, 고유한 `username_key`, `salt`, `password_hash`, `created_at` |
| `sessions` | `token_hash` 기본 키, `user_id`, `expires_at`(Unix 밀리초) |
| `records` | `(user_id, song_id, difficulty)` 복합 기본 키, `status`, `updated_at`(ISO 문자열) |

기록 난이도는 `expert`, `hard`, `normal`, `easy`, 상태는 `clear`, `fc`, `ap`입니다. 미기록은 DB 행이 없는 상태입니다. 클라이언트는 `${songId}:${difficulty}`를 키로 사용하는 Map을 구성합니다. 레이팅 결과는 DB에 저장하지 않고 카탈로그와 기록으로 계산합니다.

사용자 이름은 NFKC 정규화·앞뒤 공백 제거 후 저장하며 소문자 비교 키로 중복을 확인합니다. 비밀번호는 무작위 salt와 scrypt로 해싱합니다. 세션 원문은 쿠키에, SHA-256 해시는 DB에 저장합니다. 쿠키명은 `bdon_session`, 속성은 `HttpOnly; SameSite=Strict; Path=/`, 수명은 30일입니다. 로컬 HTTP용으로 `Secure`는 설정되어 있지 않습니다.

## HTTP API

응답은 JSON이며 오류는 `{ "error": "사용자에게 표시할 메시지" }` 형식입니다. 수정 요청에는 동일 출처 `Origin`이 필요합니다. JSON 본문은 `Content-Type: application/json`이며 기본 최대 4096바이트, 일괄 저장만 최대 1MiB입니다. Node 서버의 `Host`는 실제 실행 포트의 `127.0.0.1` 또는 `localhost`만 허용하며, Worker는 로컬 개발 주소를 제외하면 HTTPS를 요구합니다.

| 메서드 | 경로 | 입력 / 결과 |
| --- | --- | --- |
| GET | `/api/catalog` | 공개 카탈로그 반환 |
| GET | `/api/me` | `{ user: { id, username } }` 또는 `{ user: null }` |
| POST | `/api/register` | `{ username, password }`; 201, 로그인 쿠키 발급 |
| POST | `/api/login` | `{ username, password }`; 200, 로그인 쿠키 발급 |
| POST | `/api/logout` | 프런트엔드는 `{}` 전송; 세션 삭제, `{ ok: true }` |
| GET | `/api/records` | 로그인 필요; `{ records: [{ songId, difficulty, status, updatedAt }] }` |
| PUT | `/api/records` | 로그인 필요; `{ records: [{ songId, difficulty, status }] }`; 변경분 일괄 반영 후 `{ ok: true }` |
| PUT | `/api/records/{songId}/{difficulty}` | 로그인 필요; `{ status: "clear" / "fc" / "ap" / null }`; 교체 또는 삭제 후 `{ record: { songId, difficulty, status, updatedAt } }` |

가입·로그인은 IP별 60초 동안 합계 20회로 제한하며 Node는 메모리, Worker는 D1 카운터를 사용합니다. 사용자 ID는 클라이언트 입력 대신 세션에서 결정합니다. 알려진 정적 자산만 제공하며 DB·엑셀·서버 소스는 HTTP로 제공하지 않습니다.

### ID 이전과 점검 모드

Node는 이전 ID 기록이 남아 있으면 시작을 중단하고 명시적인 이전 명령을 안내합니다. Worker는 이전 ID가 남아 있는 동안 로그인 사용자의 기록 접근을 503으로 차단합니다. `RECORDS_MAINTENANCE=1`은 인증 여부와 무관하게 모든 기록 경로를 503으로 막고 공개 카탈로그는 유지합니다. 기본값은 `0`입니다. [이전 절차](SONG_IDS.md)를 참고합니다.

## 검증 방법

`npm test`는 임시 폴더와 DB를 만들고 테스트 후 정리합니다. 실제 `.local/bdon.sqlite`를 사용하지 않습니다. HTTP 통합 테스트에는 루프백 접속 권한이 필요합니다. 샌드박스에서 `connect EACCES 127.0.0.1`이 발생하면 환경의 네트워크 제한 여부를 확인합니다.

2026-10-29 로고 추가 후 전체 테스트 58개·Workers dry-run을 통과했습니다. 새 로고의 Node 응답·Pages 복사·Workers 응답과 원본 바이트 보존도 기존 자산 테스트에 포함됩니다. 이전 계약은 두 계정의 기존 92곡 × 4난이도 736개 기록과 무관한 기록을, 일괄 저장 계약은 현재 376차트를 검증합니다. 2026-10-28 운영에서는 별도로 160개 기록의 ID 대응·상태·시각·계정·세션·레이팅 보존을 확인했습니다. 10월 29일에는 운영 사용자 기록의 신규 체크·해제나 DB 이전을 하지 않았습니다.

10월 29일 수동 UI 확인은 로컬 데스크톱에서 기타 필터를 선택했을 때 CRYCHIC 곡에 새 로고가 흰 액자·블루 테두리 안에 표시되는지 확인한 범위입니다. Workers 운영 자산과 Pages 공개 코드·로고·카탈로그도 확인했습니다. 모바일·로그인·편집·저장 수동 검증을 당일 새로 실행한 것으로 기록하지 않습니다.

UI를 바꾼 경우 다음을 수동으로 확인합니다.

1. 비로그인 카탈로그 표시, 로그인 후 편집·저장·취소, 로그아웃 후 기록 비표시.
2. 같은 행에서 상태 교체·해제, 난이도 탭 전환, 새로고침 후 기록 유지.
3. 레벨 정렬, 검색·필터, `기타` 선택 시 CRYCHIC 악곡 표시 및 실제 밴드명 유지.
4. 행 레이팅의 레벨 왼쪽 표시와 갱신, 요약 오른쪽의 전체 레이팅 및 집계 기준.
5. 데스크톱·모바일에서 체크박스 접근과 가로 넘침 여부.

### 편집 모드와 일괄 저장

로그인 후 `기록 편집`을 누르면 저장 당시 Map을 복사해 기준값으로 보관합니다. 체크는 화면의 Map만 수정하고 요약·레이팅·행을 즉시 다시 계산합니다. `저장`은 모든 난이도에서 기준값과 다른 항목만 한 번의 `PUT /api/records`로 전송합니다. 여러 번 바꾼 항목은 최종 상태만 보내고, 원래대로 되돌린 항목은 보내지 않습니다. 빈 변경분과 취소는 HTTP 요청을 만들지 않습니다.

저장 성공 시 편집을 종료하고 체크박스를 비활성화합니다. 실패 시 기준값·임시 기록을 유지해 재시도할 수 있습니다. 저장 중에는 체크·저장·취소를 비활성화해 중복 요청을 방지합니다. 계정 전환과 로그아웃은 편집 종료 후 허용하며, 로그인 만료 오류도 임시 기록을 유지합니다. 이때 명시적으로 취소하면 임시 기록을 버리고 로그인 창을 엽니다. 새로고침 전 미저장 경고만 제공하며 자동 임시 저장은 없습니다.

일괄 API는 카탈로그의 악곡·난이도·상태·중복 키와 최대 항목 수(곡 수 × 4)를 전부 검증한 뒤 쓰기 작업을 시작합니다. `null`은 해당 계정의 해당 차트만 삭제하며 생략한 차트는 유지합니다. JSON 입력을 사용하는 삭제·upsert 두 SQL문을 SQLite 트랜잭션 또는 D1 `batch()`로 원자적으로 실행하므로 전체 380차트도 SQL 쿼리 수가 늘지 않습니다. 단건 PUT은 기존 클라이언트 호환을 위해 유지합니다.

`tests/editor.test.mjs`는 실제 프런트엔드 코드를 jsdom에서 실행해 체크·필터·난이도 변경 시 통신 0회, 저장 1회, 취소·무변경 0회, 실패 후 재시도·중복 저장 방지·만료 세션을 검증합니다. `tests/batch-contract.mjs`는 같은 계약을 Node와 실제 D1에 적용해 전체 차트 저장, 계정 분리, 잘못된 요청 전체 거부와 강제 DB 오류 시 롤백을 검증합니다. 개발 의존성을 설치해 테스트하려면 Node.js 24.15 이상을 사용합니다.

## 클라우드 운영 인계

Workers·D1 계정 저장은 <https://bdon-record.kh12.workers.dev>에 배포되어 있습니다. 사용자가 초기 D1 생성·migration·첫 배포를 완료했으며 편집 모드와 네이비 테마도 이후 반영했습니다. 기존 로컬 DB를 D1으로 이전하는 기능은 아직 없습니다. 명령과 연결 ID는 [Cloudflare 안내](CLOUDFLARE.md)를 참고합니다.

- Workers 코드는 현재 API 및 `(user_id, song_id, difficulty)` 제약을 보존하고 D1 비동기 접근을 사용합니다. 운영 D1에 `0001`·`0002`가 적용됐고 동일 SQLite 내 ID 이전 도구도 있습니다. 로컬 계정의 D1 이관은 별도 미구현입니다.
- Workers는 화면과 API를 동일 출처에서 제공하고 HTTPS 세션 쿠키·Origin 검사·D1 로그인 제한을 적용합니다. 기존 Node 서버의 루프백 Host 제한은 그대로 유지합니다.
- GitHub Pages는 상대 자산 경로를 사용하는 읽기 전용 미리보기입니다. Cloudflare 버전은 화면과 API를 동일 출처에서 제공하므로 별도 API URL이나 CORS 설정 없이 동작합니다.
- 2026-10-28 운영에서 D1 백업·임시 복원·ID 이전·전후 보존을 확인했고, 10월 29일 로고 배포에는 DB 변경이 없습니다. 이후 인증·저장·UI 변경 시 관련 운영 동작과 CPU 제한·동시 부하는 별도로 검증합니다. 로컬 DB를 저장소에 업로드하는 방식으로 이전하지 않습니다.
- UID 불러오기는 [별도 조사 문서](UID_API_RESEARCH.md)를 기준으로 실제 데이터 접근 방법과 곡 ID 대응표부터 검증합니다. UID 자체를 사이트 로그인 수단이나 계정 소유 증명으로 사용하지 않습니다.

Pages 자동 배포 workflow와 Cloudflare용 `wrangler.jsonc`가 포함되어 있습니다. Cloudflare 인증 토큰은 저장소에 없습니다. Pages 초기 설정·운영 방법은 [배포 문서](DEPLOYMENT.md)를 참고합니다. 마무리 작업 지시를 받으면 [작업 지침](../AGENTS.md#마무리-작업)에 따라 README·HANDOFF·각 인계 문서와 GitHub README를 그날 결과로 갱신합니다.
