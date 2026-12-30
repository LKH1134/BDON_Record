# Cloudflare Workers + D1 실행·배포

## 2026-12-31 신곡 4곡과 YouTube 검색 링크 (최신)

최종 코드 `2feee18`을 `main`에서 `npm run deploy:worker`로 배포했습니다. 운영 버전은 `157a4c69-c943-4d40-9948-1ac4d955499c`이며 마지막 배포에서 변경된 정적 파일은 `/catalog.json` 하나입니다. D1 스키마 변경은 없습니다.

- 전체 테스트 61개와 Workers dry-run을 통과했습니다.
- 운영 `/`, `/app.js`, `/styles.css`가 모두 HTTP 200이고 빌드 결과와 일치했습니다. `/catalog.json`과 `/api/catalog`(6회)의 108곡 전체가 로컬과 일치했습니다. 여기에는 신곡 4곡과 `101007`의 MyGO!!!!! 전용 검색어가 포함됩니다.
- 이 비교는 공개 자산과 데이터 기준입니다. YouTube 검색 결과 순위나 사용자 계정의 기록 저장은 검증 대상에서 제외했습니다.

## 2026-12-24 신곡 2곡 배포

무겐다이 뮤타입 커버 「ずうっといっしょ！ / 쭈욱 함께!」(`302006`, `24 / 18 / 13 / 8`)와 일가 Dumb Rock! 오리지널 「ライド・オン・プライド！ / 라이드 온 프라이드」(`501006`, `26 / 19 / 13 / 8`)를 추가해 현재 104곡·416차트(오리지널 72곡·커버 32곡)입니다.

- 데이터 커밋 `c8fa6cb`를 `main`에 푸시한 뒤 CLI(`npm run deploy:worker`)로 운영 배포했습니다. 운영 버전은 `11feeb46-43ab-477e-9cab-699bcf5d0a4f`이며 변경 자산 `/catalog.json` 1개를 업로드했습니다.
- 배포 전 전체 테스트 60개·importer 테스트 4개·Workers dry-run을 통과했습니다. 배포 후 운영 `/`·`/api/me` 200, 비로그인 `/api/records` 401과 운영 `/api/catalog` 6회 연속 확인(104곡, 생성 시각 제외 로컬 일치)을 확인했습니다.
- `c8fa6cb`의 [Pages 배포](https://github.com/LKH1134/BDON_Record/actions/runs/51608127069)도 성공했고 공개 `catalog.json`이 로컬과 일치합니다.
- D1 migration `0001`·`0002`와 `RECORDS_MAINTENANCE=0`을 유지합니다. DB migration·운영 기록 편집·화면 수동 확인은 하지 않았으며, 이번 인계 문서 마무리에서는 Workers 재배포나 DB migration을 실행하지 않습니다.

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

Strings 시트를 없애고 원문·번역명을 Songs에 합쳤습니다. Songs는 `index / 원문 / 번역명 / 밴드 / 곡 분류 / Expert / Hard / Normal / Easy` 9열이고 카탈로그 `songs`에 `original`·`translated`가 들어가며 `strings`·`nameId`는 없습니다. 기존 100곡의 이름·밴드·분류·레벨은 같습니다. `test`를 `8d0b17b`로 `main`에 병합하고 Workers 운영 버전 `d10ee1b0-d2ed-4154-991a-45818a38216d`으로 배포했습니다. [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/47824629559)도 성공했고 양쪽 공개 카탈로그·`app.js`가 로컬과 일치합니다. DB migration은 필요 없었습니다.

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

11-30 배포는 `wrangler deployments list`로 확인했으며 업로드 자산 내역은 기록되지 않았습니다. D1 migration 0001·0002와 `RECORDS_MAINTENANCE=0`은 그대로입니다. 문서 반영만을 위한 Workers 재배포는 하지 않습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-19 신곡 갱신

무겐다이 뮤타입 오리지널 「KEEP ON」을 정식 ID `301018`(임시 `991001`)·문자열 `2097`, Expert / Hard / Normal / Easy `25 / 16 / 12 / 7`로 추가했습니다. 현재 97곡·97개 문자열·388차트, 오리지널 67곡·커버 30곡입니다. 기존 96곡과 입력 원본의 Strings 전체를 보존했습니다.

`test`에서 전체 테스트 60개와 Workers dry-run을 통과한 후 데이터 커밋 `9de4851`을 `main`에 fast-forward 반영·푸시했습니다. Workers 운영 버전은 `7fbb7894-73cd-4a80-869c-9046ca17fec9`이며 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/44542760027)도 성공했습니다. 양쪽 공개 카탈로그 전체와 코드·이미지 10개가 로컬과 일치합니다. 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401을 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

검증한 main에서 CLI로 카탈로그 자산 1개를 업로드했습니다. D1 migration 0001·0002와 점검 모드 `RECORDS_MAINTENANCE=0`을 유지합니다. 문서 반영만을 위한 Workers 재배포는 하지 않습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-12 신곡 갱신

2026-11-12: MyGO!!!!! 오리지널 「世点彩 / 세피아」를 정식 ID `101019`(임시 `991001`)·문자열 `2096`, Expert / Hard / Normal / Easy `24 / 17 / 13 / 7`로 추가했습니다. 현재 96곡·96개 문자열·384차트, 오리지널 66곡·커버 30곡입니다. 기존 95곡·문자열과 레이팅 계산을 보존했습니다.

`test`에서 전체 테스트 60개와 Workers dry-run을 통과한 뒤 데이터 커밋 `af223b1`을 `main`에 fast-forward로 반영·푸시했습니다. Workers 운영 버전은 `790117f7-df2e-4091-b8b3-0fa02b351abf`입니다. [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/43234846945)도 성공했습니다. 양쪽 공개 카탈로그 전체·코드/이미지 10개의 로컬 일치와 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401을 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

검증한 `main`에서 Workers를 배포했으며 카탈로그 자산만 새로 업로드했습니다. D1 migration과 점검 모드 `RECORDS_MAINTENANCE=0`을 유지합니다. 배포 결과 문서만을 위한 Workers 재배포는 하지 않습니다. 이번 환경에서는 기본 OAuth의 localhost 콜백 연결이 실패해 `wrangler login --device`로 기기 인증을 완료했습니다. 같은 오류가 재현되면 기기 인증을 사용할 수 있습니다.

### 2026-11-12 운영 인계 마무리

Workers 운영 버전 `790117f7-df2e-4091-b8b3-0fa02b351abf`, D1 migration `0001`·`0002`, 점검 모드 `0`을 유지합니다. 오늘 신곡 배포 단계에서 운영 응답과 카탈로그·코드·이미지 일치를 확인했습니다. `6a772fc`의 [Pages 배포](https://github.com/LKH1134/BDON_Record/actions/runs/43235808484)도 성공했습니다. 이번 마무리는 문서만 반영하므로 Workers 재배포·DB migration·운영 사용자 기록 편집은 하지 않습니다. CLI 로그인에서 localhost 콜백 실패 시 사용한 `wrangler login --device` 절차를 위에 남겼으며 인증 코드·토큰은 문서에 저장하지 않습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-10 신곡 갱신

2026-11-10: Ave Mujica 오리지널 「ふたつの月 ~Deep Into The Forest~ / 두개의 달 ~Deep Into The Forest~」를 정식 ID `201019`(임시 `991001`)·문자열 `2095`, 레벨 `25 / 18 / 11 / 6`으로 추가했습니다. 현재 95곡·95개 문자열·380차트, 오리지널 65곡·커버 30곡입니다. 기존 94곡·문자열과 레이팅 계산은 보존했습니다.

전체 테스트 60개·Workers dry-run 통과 후 `main`의 데이터 커밋 `99a911f`를 Workers 운영에 배포했습니다. 버전은 `081663dd-588c-4d37-b267-d73de47b17ea`입니다. 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401과 카탈로그 및 코드·이미지 10개의 로컬 일치를 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

### 2026-11-10 배포 마무리

오늘 `main`에서 `npm run deploy:worker`로 카탈로그 자산 1개를 업로드했습니다. 운영 버전 `081663dd-588c-4d37-b267-d73de47b17ea`와 점검 모드 `0`을 유지합니다. 계정·기록·D1 migration은 변경하지 않았습니다. [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/42809122868)도 성공했으며 Pages 공개 카탈로그와 코드·이미지의 로컬 일치를 확인했습니다. 이번 문서 마무리에는 Workers 재배포·DB migration을 실행하지 않습니다. Workers Git 자동 배포 연결 여부는 여전히 확인되지 않았습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

당시 패치 (2026-11-02): 신곡 `502006` 추가 후 94곡·376차트이며 레이팅은 같은 곡의 여러 난이도를 포함한 상위 50개 차트를 합산합니다. `test`에서 전체 테스트 60개·Workers dry-run을 통과했습니다. 검증한 패치를 `b1cef7d`로 `main`에 병합·푸시하고 Workers 운영과 [Pages 배포](https://github.com/LKH1134/BDON_Record/actions/runs/41463308953)를 완료했습니다. 양쪽 공개 자산·카탈로그와 배포 코드의 108.6점 예시를 확인했습니다. 운영 버전은 `0f2456a8-ca13-4104-bbda-ef715a898028`입니다. 상세 결과는 [HANDOFF](../HANDOFF.md)를 기준으로 합니다. DB migration은 필요하지 않습니다. 아래 기존 배포 이력의 곡 수·버전은 해당 작업 당시 기록입니다.


갱신일: 2026-11-02. 루트 중복 파일 정리 후 사용자 요청으로 검증한 `main`을 Workers 운영에 배포했습니다. 운영은 <https://bdon-record.kh12.workers.dev>이며 94곡·376차트와 계정별 기록 저장을 제공합니다. GitHub Pages는 별도 읽기 전용 미리보기입니다.

## 현재 운영 상태

| 항목 | 상태 |
| --- | --- |
| Worker / D1 이름 | `bdon-record` |
| D1 Database ID | `5e15c295-24e9-443d-b9f6-fedc67fd3e87` |
| 바인딩 | D1 `DB`, 정적 자산 `ASSETS` |
| 설정 / API | `wrangler.jsonc` / `worker/index.mjs` |
| Workers 버전 | `157a4c69-c943-4d40-9948-1ac4d955499c` |
| 적용된 migration | `0001_accounts.sql`, `0002_song_ids.sql` |
| 기록 점검 모드 | `RECORDS_MAINTENANCE=0` (해제) |

D1 이름·ID는 대상 확인용 식별자이며 인증값이 아닙니다. Cloudflare 계정은 이 D1이 속한 계정을 사용합니다.

## 2026-11-02 정리 변경 배포 결과

- `983414f`의 중복 이미지·완료된 개편 초안 삭제를 `main`에 푸시했습니다. 실제 공개 자산·코드·데이터·DB 설정은 변경하지 않았습니다.
- 전체 테스트 58개와 Workers dry-run을 통과했습니다. 사용자 요청으로 `npm run deploy:worker`를 실행했으며 자산 변경 업로드는 없었습니다. DB migration은 실행하지 않았습니다.
- 운영 화면·카탈로그·사용자 조회의 200, 비로그인 기록 접근의 401, 카탈로그와 JS/CSS·헤더 이미지·로고 6개의 로컬 일치를 확인했습니다. 운영 사용자 기록 편집과 모바일·로그인 UI 수동 확인은 오늘 수행하지 않았습니다.
- 정리 커밋의 [Pages workflow](https://github.com/LKH1134/BDON_Record/actions/runs/41389182123)도 성공했으며 공개 카탈로그·코드·이미지의 로컬 일치를 확인했습니다.
- 결과 인계 `3599326`의 [Pages workflow](https://github.com/LKH1134/BDON_Record/actions/runs/41389448869)와 GitHub README 반영까지 확인했습니다. 마무리 문서 작업은 Workers 버전 `a46f6189-4e92-40e6-80c0-7e126200bf80`·D1·점검 모드 설정을 유지합니다.
- Wrangler 로그를 프로젝트의 `.local/wrangler-logs/`에 저장했습니다. 문서 갱신 후 추가 Workers 배포는 필요하지 않습니다.

## 2026-10-29 로고 배포 결과

- 기타 분류(CRYCHIC)의 임시 아이콘을 사용자 제공 투명 WebP 로고로 교체하고 `test` 검증 후 `main`에서 배포했습니다.
- 전체 테스트 58개와 Workers dry-run을 통과했습니다. 운영 JS·새 로고·카탈로그의 SHA-256이 로컬 파일과 일치합니다.
- `/`, `/api/catalog`, `/api/me`의 200과 비로그인 `/api/records`의 401을 확인했습니다. DB migration과 사용자 기록 변경은 없습니다.
- `7b3d3e9`의 [Pages workflow](https://github.com/LKH1134/BDON_Record/actions/runs/40813019858)도 성공했고 공개 미리보기의 새 로고·화면 코드·카탈로그 내용을 확인했습니다. `main`·`test`와 양쪽 원격을 동기화했습니다.
- 10월 29일 마무리 문서 갱신은 GitHub README와 인계 문서 반영 작업입니다. Workers 버전과 D1은 유지하며 문서 갱신만을 위한 운영 재배포는 필요하지 않습니다.

## 2026-10-28 검증·배포 결과

- 6자리 곡 ID·분류 개편과 「怪物 / KAIBUTSU」 추가를 `test`에서 검증하고 `main`에 병합했습니다.
- 엑셀/카탈로그의 93곡·93개 문자열·372차트 일치, 기존 92곡의 이름·밴드·레벨과 이전 대응표를 확인했습니다.
- 전체 테스트 58개와 Workers dry-run을 통과했습니다.
- 점검 모드에서 D1 전체 export를 백업하고 임시 메모리 DB 복원으로 유효성을 확인했습니다.
- `0002_song_ids.sql`로 운영 기록 160개를 이전하고 새 ID 대응·상태·수정 시각·계정·세션·레이팅 합계 보존을 확인했습니다.
- 점검 모드를 해제한 뒤 운영 화면·카탈로그·JS/CSS·로고와 비로그인 기록 접근 보호를 확인했습니다.

백업·전후 검증 자료는 `.local/deploy-song-ids/`의 Git 제외 자료입니다. 파일 위치와 상세 이력은 [HANDOFF](../HANDOFF.md)에 있습니다. 실제 Node 로컬 사용자 DB는 이전하지 않았습니다.

## 설치와 로컬 검증

Node.js 24.15 이상과 Python 3을 준비합니다. Python은 엑셀 변환과 importer 테스트에 사용합니다.

```powershell
npm ci
# 엑셀 변경 시
npm run sync-data

# 로컬 D1에 미적용 migration 반영
npm run db:local
npm run dev:worker
```

기본 주소는 `http://127.0.0.1:8787`입니다. `.wrangler/`의 로컬 D1, Node의 `.local/bdon.sqlite`, 운영 D1은 별도 DB입니다. 로컬 화면의 CLOUD MODE는 실행 모드를 의미하며 데이터가 운영에 저장된다는 뜻이 아닙니다.

```powershell
npm test
npm run check:worker
```

테스트는 임시 SQLite·Miniflare D1으로 계정·세션·기록 격리, 376차트 일괄 저장, 오류 롤백, ID 이전·반복 실행·충돌·점검 모드와 레이팅을 검증합니다. `check:worker`는 번들·바인딩의 dry-run이며 실제 업로드를 하지 않습니다. 루프백 EACCES가 발생하면 로컬 접속 제한을 확인합니다.

## 로그인과 DB 대상 확인

```powershell
npx wrangler login
npx wrangler whoami
npx wrangler d1 migrations list DB --remote
```

브라우저에서 직접 로그인합니다. 여러 계정이 있다면 위 D1이 속한 계정을 선택합니다. 인증 토큰·세션·테스트 비밀번호는 저장소나 문서에 넣지 않습니다.

## D1 migration

현재 운영에는 아래 두 migration이 적용됐습니다.

| 파일 | 역할 |
| --- | --- |
| `migrations/0001_accounts.sql` | 계정·세션·기록·로그인 제한 테이블 생성 |
| `migrations/0002_song_ids.sql` | 기존 곡 ID 92개를 새 6자리 ID로 대응시켜 기록 이전 |

새 D1을 만들거나 실제 미적용 migration이 있을 때 대상과 목록을 확인하고 실행합니다.

```powershell
npm run db:remote
```

이 명령은 원격 D1을 변경합니다. Wrangler는 `d1_migrations` 이력으로 미적용 항목만 실행합니다. 기존 운영 DB를 초기화하거나 초기 SQL을 수동으로 중복 적용하지 않습니다.

`0002_song_ids.sql`은 곡 ID만 바꾸며 계정·상태·수정 시각을 보존합니다. 적용 후에는 단순 코드 롤백만으로 이전 ID를 사용하는 구버전을 복원할 수 없으므로, 문제가 생기면 점검 상태에서 코드와 DB의 대응을 함께 확인합니다. 전체 절차는 [Songs 인덱스](SONG_IDS.md)를 따릅니다.

## Workers 운영 업데이트

큰 기능은 `test`에서 로컬 검증하고 공개 반영 요청이 있는 변경을 `main`에 병합합니다. 이후 검증한 `main`에서 배포합니다.

일반 코드·데이터 업데이트는 다음 순서입니다.

```powershell
npm test
npm run check:worker
npm run deploy:worker
```

엑셀이 바뀌었다면 먼저 `npm run sync-data`를 실행해 JSON을 갱신합니다. 원격 DB 변경이 필요하면 배포 전에 migration 목록·백업·적용 순서를 별도로 확인합니다.

기존 기록 ID를 변경해야 하는 경우에는 기록 요청을 잠시 차단하고 검증 후 다시 엽니다.

```powershell
# 기록 조회·저장 점검 모드
npm run deploy:worker -- --var RECORDS_MAINTENANCE:1

# 백업 파일은 새 이름을 지정하고 Git 제외 위치에 보관
npx wrangler d1 export DB --remote --output .local/d1-before-change.sql

# 대상·미적용 목록과 충돌 여부 확인 후 적용
npm run db:remote

# 전후 기록·계정·세션·레이팅 보존 확인 후 점검 해제
npm run deploy:worker
```

실제 백업은 덮어쓰지 않는 새 경로를 사용하고 임시 DB 복원으로 유효성을 확인합니다. SQL export와 전후 비교 자료를 Git에 넣지 않습니다. 기본 `RECORDS_MAINTENANCE` 값은 `0`이며 점검 모드에서는 기록 경로가 503을 반환합니다. 이전 ID 기록이 남아 있는 새 Worker도 로그인 사용자의 기록 접근을 차단합니다.

`deploy:worker`는 `build:worker`로 `dist-worker/`를 준비한 뒤 화면·API를 배포합니다. `build:pages`의 `dist/`는 GitHub Pages용입니다.

### 배포 후 확인

- `/`, `/api/catalog`, `/catalog.json`의 응답과 검증한 카탈로그·자산의 일치
- 점검 모드 해제, 비로그인 기록 요청 401, 로그인 세션과 계정별 기록
- 변경 시 기존 기록 수·상태·시각·레이팅 합계 보존
- 임시 QA 계정·로컬 테스트의 편집·저장·취소·일괄 저장 계약
- Pages workflow 성공과 공개 카탈로그 일치

2026-10-28 운영 확인은 기존 사용자 기록의 추가 편집 없이 수행했습니다. 실제 브라우저의 PC·모바일 편집·저장 확인 기록은 이전 UI 작업 기준이며, UI가 바뀌면 다시 검증합니다.

## GitHub 자동 배포 구분

`main` 푸시는 [Pages workflow](DEPLOYMENT.md)를 실행합니다. 현재 확인한 Workers 배포는 CLI 실행이며 Cloudflare Git 자동 배포 연결 여부는 확인되지 않았습니다. 푸시만으로 Workers 운영 반영을 완료했다고 판단하지 않습니다.

향후 Cloudflare Git 배포를 연결한다면 저장소 `LKH1134/BDON_Record`, 브랜치 `main`, Node.js 24.15 이상, `npm ci`, `npm run build:worker`, `npx wrangler deploy`를 기준으로 설정합니다. DB migration은 자동 배포와 분리합니다.

문서만 갱신하는 작업에는 Workers 재배포·DB migration이 필요하지 않습니다.

## 인증·저장 동작

- 비밀번호는 salt와 scrypt, 세션 토큰은 SHA-256 해시로 저장합니다.
- 운영 HTTPS 쿠키는 `__Host-bdon_session`, `Secure`·`HttpOnly`·`SameSite=Strict`·`Path=/`, 수명 30일입니다. Node 로컬 쿠키는 `bdon_session`입니다.
- 쓰기 요청은 동일 Origin만 허용하고 사용자 ID는 세션에서 결정합니다.
- 가입·로그인은 IP별 60초간 합계 20회로 제한합니다. D1에는 IP 원문 대신 해시 키를 보관합니다.
- 기록 일괄 저장은 검증 후 삭제·upsert를 단일 D1 batch로 적용합니다.
- 매시간 Cron이 만료된 세션·로그인 제한 자료를 정리합니다.
- Node 계정의 D1 이관, 게임 UID 자동 수집, 비밀번호 찾기·이메일 인증은 미구현입니다. 같은 SQLite 안의 곡 ID 이전 도구와 구분합니다.

공식 참고: [D1 migrations](https://developers.cloudflare.com/d1/reference/migrations/), [Workers 정적 자산](https://developers.cloudflare.com/workers/static-assets/binding/), [Node crypto 호환성](https://developers.cloudflare.com/workers/runtime-apis/nodejs/crypto/).
