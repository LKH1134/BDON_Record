# GitHub Pages 배포 인계

## 2026-12-31 신곡 4곡과 YouTube 검색 링크 (최신)

신곡 4곡(`536a0a9`), 전체 108곡의 YouTube 링크(`543681d`), 春日影 검색어 분리(`2feee18`)를 반영했습니다. 전체 테스트 61개와 dry-run을 통과하고 [Workers 운영 검증](CLOUDFLARE.md)을 마쳤습니다.

문서 정리 직전 [Pages 실행](https://github.com/LKH1134/BDON_Record/actions/runs/52792582327)은 대기 중이었고 공개 카탈로그는 104곡이었습니다. `main` 푸시 시 앞선 실행이 취소될 수 있으므로 [최신 실행](https://github.com/LKH1134/BDON_Record/actions)과 공개 `catalog.json`의 108곡 및 `101007` 검색어를 확인합니다. 문서만 갱신할 때는 별도 Workers 배포나 DB migration을 실행하지 않습니다.

## 2026-12-24 신곡 2곡 배포

신곡 2곡(`302006` 「ずうっといっしょ！ / 쭈욱 함께!」, `501006` 「ライド・オン・プライド！ / 라이드 온 프라이드」)을 반영한 데이터 커밋 `c8fa6cb`의 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/51608127069)가 성공했습니다. 공개 `catalog.json`의 104곡·416차트(`302006`·`501006` 포함)가 생성 시각을 제외하면 로컬과 일치함을 확인했습니다.

- 앞선 신곡 배포 단계에서 전체 테스트 60개·importer 테스트 4개·Workers dry-run과 Workers 운영 배포(버전 `11feeb46-43ab-477e-9cab-699bcf5d0a4f`)를 완료했습니다.
- 결과 문서 커밋(`ae03da1`) 및 이번 전체 인계 문서 마무리 커밋도 `main` 푸시 시 Pages 자동 workflow 대상이지만, Workers 운영과 D1에는 영향을 주지 않으며 Workers 재배포·DB migration은 실행하지 않습니다.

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

Pages 카탈로그의 생성 시각은 CI에서 다시 만들어져 로컬과 다르며, 내용 비교는 생성 시각을 빼고 했습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-19 신곡 갱신

무겐다이 뮤타입 오리지널 「KEEP ON」을 정식 ID `301018`(임시 `991001`)·문자열 `2097`, Expert / Hard / Normal / Easy `25 / 16 / 12 / 7`로 추가했습니다. 현재 97곡·97개 문자열·388차트, 오리지널 67곡·커버 30곡입니다. 기존 96곡과 입력 원본의 Strings 전체를 보존했습니다.

`test`에서 전체 테스트 60개와 Workers dry-run을 통과한 후 데이터 커밋 `9de4851`을 `main`에 fast-forward 반영·푸시했습니다. Workers 운영 버전은 `7fbb7894-73cd-4a80-869c-9046ca17fec9`이며 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/44542760027)도 성공했습니다. 양쪽 공개 카탈로그 전체와 코드·이미지 10개가 로컬과 일치합니다. 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401을 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

공개 정적 모드와 카탈로그·자산 일치를 확인했습니다. 카탈로그 생성 시각과 텍스트 줄바꿈은 정규화해 비교했습니다. 결과 문서 푸시도 Pages workflow 대상입니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-12 신곡 갱신

2026-11-12: MyGO!!!!! 오리지널 「世点彩 / 세피아」를 정식 ID `101019`(임시 `991001`)·문자열 `2096`, Expert / Hard / Normal / Easy `24 / 17 / 13 / 7`로 추가했습니다. 현재 96곡·96개 문자열·384차트, 오리지널 66곡·커버 30곡입니다. 기존 95곡·문자열과 레이팅 계산을 보존했습니다.

`test`에서 전체 테스트 60개와 Workers dry-run을 통과한 뒤 데이터 커밋 `af223b1`을 `main`에 fast-forward로 반영·푸시했습니다. Workers 운영 버전은 `790117f7-df2e-4091-b8b3-0fa02b351abf`입니다. [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/43234846945)도 성공했습니다. 양쪽 공개 카탈로그 전체·코드/이미지 10개의 로컬 일치와 운영 화면·카탈로그·사용자 조회 200, 비로그인 기록 접근 401을 확인했습니다. DB migration·운영 사용자 기록 편집·실제 모바일/로그인 UI 수동 검증은 수행하지 않았습니다.

공개본의 정적 모드와 96곡·384차트를 확인했습니다. 카탈로그 생성 시각과 텍스트 줄바꿈을 정규화해 로컬과 비교했습니다. 문서 갱신 커밋도 Pages 자동 workflow 대상이며 Workers·D1에는 영향을 주지 않습니다.

### 2026-11-12 Pages 인계 마무리

신곡 커밋 `af223b1`에 이어 배포 결과 인계 `6a772fc`의 [전체 CI·Pages 배포](https://github.com/LKH1134/BDON_Record/actions/runs/43235808484)가 성공했습니다. 오늘 신곡 배포 단계에서 공개 정적 모드·96곡·96개 문자열·384차트와 전체 카탈로그·코드/이미지 10개의 로컬 일치를 확인했습니다. GitHub README의 로컬 Git blob SHA 일치도 확인했습니다. 이번 마무리 문서 푸시도 자동 workflow 대상이며 Workers·D1은 변경하지 않습니다.

이하 날짜별 기록은 당시 이력입니다. 현재 상태는 위 최신 기록을 우선합니다.

## 2026-11-10 신곡·마무리 배포

`main`의 `4f2af46`에 대한 [Pages CI·배포](https://github.com/LKH1134/BDON_Record/actions/runs/42809122868)가 성공했습니다. Ave Mujica 오리지널 「ふたつの月 ~Deep Into The Forest~」(`201019`·문자열 `2095`, 레벨 `25 / 18 / 11 / 6`)을 포함해 95곡·95개 문자열·380차트입니다. 공개 페이지의 정적 모드와 전체 카탈로그·코드/이미지 10개의 로컬 일치를 확인했습니다. 카탈로그 생성 시각과 텍스트 줄바꿈을 정규화했습니다.

오늘 신곡 배포 단계에서 전체 테스트 60개·Workers dry-run을 통과하고 Workers 운영 배포를 완료했습니다. `test`는 `main`에 fast-forward로 동기화했습니다. 이번 마무리는 문서만 커밋·푸시하며 Pages 자동 workflow가 실행됩니다. Workers 재배포·DB migration은 하지 않습니다. 과거 배포 기록은 아래 날짜를 기준으로 읽습니다.

당시 패치 (2026-11-02): 신곡 `502006` 추가 후 94곡·376차트이며 레이팅은 같은 곡의 여러 난이도를 포함한 상위 50개 차트를 합산합니다. `test`에서 전체 테스트 60개·Workers dry-run을 통과했습니다. 검증한 패치를 `b1cef7d`로 `main`에 병합·푸시하고 Workers 운영과 [Pages 배포](https://github.com/LKH1134/BDON_Record/actions/runs/41463308953)를 완료했습니다. 양쪽 공개 자산·카탈로그와 배포 코드의 108.6점 예시를 확인했습니다. 운영 버전은 `0f2456a8-ca13-4104-bbda-ef715a898028`입니다. 상세 결과는 [HANDOFF](../HANDOFF.md)를 기준으로 합니다. DB migration은 필요하지 않습니다. 아래 기존 배포 이력의 곡 수·버전은 해당 작업 당시 기록입니다.


갱신일: 2026-11-02 마무리. 루트 정리 `983414f`에 이어 결과 인계 `3599326`의 [Pages workflow](https://github.com/LKH1134/BDON_Record/actions/runs/41389448869)도 성공했습니다. 공개 자산은 `public/`에서 복사하며 삭제한 `images/`를 참조하지 않습니다. 공개 자산 13개와 6자리 곡 ID·분류는 유지하며 최신 카탈로그는 94곡입니다.

## 공개 범위

사용자의 2026-10-26 배포 요청에 따라 <https://lkh1134.github.io/BDON_Record/>에 읽기 전용 미리보기를 제공합니다. 운영 계정 저장 페이지는 별도 주소 <https://bdon-record.kh12.workers.dev>입니다. 2026-10-29 로고 기능 배포 기준 커밋 `7b3d3e9`의 [Pages workflow](https://github.com/LKH1134/BDON_Record/actions/runs/40813019858)가 성공했습니다.

- Pages 빌드 기준 108곡·432차트 목록과 YouTube 검색 링크, 난이도 탭, 곡명·원문·밴드 검색, 밴드·기록 필터, 레벨 정렬. 개인 기록이 없는 미리보기이므로 기록 필터의 clear/fc/ap 결과는 비어 있습니다.
- 공개본의 계정 로그인과 체크박스 저장은 비활성화합니다. 개인 레이팅과 기록 수는 `—`로 표시합니다.
- 로컬 서버의 계정·기록·레이팅 기능은 유지합니다. Pages에서 로컬 SQLite에 접근하거나 로컬 계정 데이터를 업로드하지 않습니다.

## 빌드와 배포 흐름

```sh
npm run sync-data
npm test
npm run build:pages
```

`scripts/build-pages.mjs`는 `dist/`에 `index.html`, `styles.css`, `app.js`, `rating.js`, `brand-icon.webp`, `catalog.json`, `.nojekyll`과 `band-logos/` 안의 로고 6개(밴드 5개·기타 분류용 1개)를 생성합니다. 총 공개 파일은 13개입니다. 다른 파일이 출력 폴더에 있으면 오류로 중단합니다. `dist/`는 Git 제외 대상입니다. 헤더 아이콘 원본은 `public/brand-icon.webp`입니다. 카탈로그에는 6자리 ID·`category`가 포함되지만 분류 표시·필터는 추가하지 않았습니다. 엑셀의 Info 안내는 JSON이나 공개 정적 자산에 포함하지 않습니다.

원본 HTML 대신 배포용 HTML에만 `<meta name="bdon-mode" content="static">`을 삽입합니다. `public/app.js`는 이 표식을 읽어 카탈로그를 같은 폴더의 `catalog.json`에서 불러오고 계정 API 요청을 하지 않습니다. `/BDON_Record/` 하위 경로에서 동작하도록 HTML 자산·홈 링크는 상대 경로를 사용합니다. 원본 HTML을 제공하는 로컬 서버는 기존 `/api/...` 경로를 계속 사용합니다.

`.github/workflows/pages.yml` 흐름:

1. `main` 푸시 또는 `workflow_dispatch`로 실행합니다.
2. Node.js 24와 Python 3.13을 준비하고 `npm ci` 후 엑셀을 변환합니다.
3. 전체 테스트와 Workers dry-run, Pages 빌드를 통과하면 정적 결과만 Pages artifact로 업로드합니다. Workers dry-run은 실제 Cloudflare 배포를 실행하지 않습니다.
4. 별도 deploy job이 `github-pages` 환경에 배포합니다. 이 job에만 `pages: write`, `id-token: write` 권한을 부여합니다.

## 저장소 설정 및 확인

사용자가 Source를 **GitHub Actions**로 설정했으며 Pages 배포 성공을 확인했습니다. 새 저장소에 옮길 때는 아래 초기 설정을 적용합니다.

1. [저장소 Pages 설정](https://github.com/LKH1134/BDON_Record/settings/pages)을 엽니다.
2. Build and deployment → Source를 **GitHub Actions**로 선택합니다.
3. [Actions](https://github.com/LKH1134/BDON_Record/actions)에서 **Deploy GitHub Pages**가 성공했는지 확인합니다. 최초 실행이 설정 전에 실패했다면 설정 후 다시 실행합니다.
4. Pages가 표시한 실제 URL에서 곡 목록 로딩·검색·레벨 정렬을 확인합니다. 로그인·저장 버튼은 비활성 상태이고 읽기 전용 안내가 보여야 합니다.

Pages 초기 설정이 없어도 코드 업로드와 빌드 준비를 완료할 수 있지만, 배포 성공으로 기록하려면 deploy job 성공 또는 실제 URL 응답 확인이 필요합니다.

## 검증 기록

- 2026-11-02 마무리: README·인계 문서 갱신 커밋 `3599326`의 [전체 CI·Pages 배포](https://github.com/LKH1134/BDON_Record/actions/runs/41389448869)가 성공했습니다. GitHub `main` README의 로컬 일치도 확인했습니다. 이번 추가 마무리 문서 푸시 역시 자동 workflow 대상이며 Workers·D1은 변경하지 않습니다.
- 2026-11-02: `983414f`의 전체 CI·Pages 배포가 성공했습니다. 공개 HTML의 200·정적 모드와 93곡·93개 문자열·372차트, JS/CSS·헤더 이미지·로고 6개가 로컬과 일치함을 확인했습니다. JS/CSS의 줄바꿈과 카탈로그 생성 시각을 정규화해 비교했습니다. UI를 새로 수동 검증한 결과는 아닙니다.
- 2026-10-29: `7b3d3e9`의 전체 CI·Pages 배포가 성공했습니다. 공개 기본 URL에서 새 로고는 원본 SHA-256 일치, JS는 줄바꿈 정규화 후 일치, 카탈로그는 빌드 생성 시각(`generatedAt`)을 제외한 내용 일치를 확인했습니다. HTML은 200·정적 모드입니다.
- 같은 날 로컬 데스크톱 브라우저에서 기타 필터·새 로고 표시를 확인했습니다. 공개 사이트의 모바일·로그인·편집 기능을 새로 수동 검증한 결과는 아닙니다.
- 2026-10-28: 전체 테스트 58개·Workers dry-run·Pages 빌드·배포가 CI에서 성공했습니다. 공개 `catalog.json`의 93곡·93개 문자열이 검증한 로컬 카탈로그와 일치함을 확인했습니다.
- 배포 자산의 허용 목록, 저장소 하위 경로 자산 링크, 원본 HTML의 로컬 모드 유지, 예상하지 않은 파일의 공개 방지를 자동 테스트합니다.
- 이전 UI 검증에서는 `/BDON_Record/` 하위 경로의 곡 로딩, 로그인·체크박스 비활성, CRYCHIC·기타 필터, 레벨 정렬·검색을 확인했습니다. 이 기록과 10월 29일 로고 확인 범위를 구분합니다.

## 이후 변경

프런트엔드 편집은 기존 `public/` 파일에서 수행합니다. 데이터는 `Data.xlsx`를 편집하고 정식 ID·분류를 확인한 뒤 JSON도 갱신합니다. 새 곡은 해당 그룹의 마지막 순번 다음을 사용하며 [Songs 규칙](SONG_IDS.md)을 따릅니다. `main`에 푸시하면 동일 파이프라인이 갱신합니다. 배포 출력물을 직접 수정하지 않습니다.

Cloudflare 계정 API·D1 저장과 네이비 테마는 이미 운영에 반영되어 있습니다. Workers 업데이트 방법은 [Cloudflare 안내](CLOUDFLARE.md)를 참고합니다. GitHub Pages는 읽기 전용 미리보기로 유지합니다.

밴드 로고 5개에 더해 2026-10-29 기타 분류(CRYCHIC)의 임시 CC 아이콘을 사용자가 제공한 투명 WebP 로고로 교체했습니다. `scripts/build-pages.mjs`는 로고 폴더와 파일명도 검증하고 `tests/pages.test.mjs`는 파일 보존과 미허용 자산 거부를 확인합니다. 향후 이미지 추가 시 양쪽 허용 목록과 복사 로직, 저장소 하위 경로에서의 로딩을 함께 점검합니다. 상세 매핑은 [개발 인계](DEVELOPMENT.md#곡-앞-밴드-로고)에 있습니다.

다음 시작 시 안내할 앨범 재킷 포함 여부와 레이팅 직관성 패치 상태는 [별도 메모](NEXT_STEPS.md)에 기록되어 있습니다. 재킷은 검토 중이고 레이팅 계수 2.0 / 2.1 / 2.2는 `test`에서 구현·검증한 뒤 `main` 병합·Workers 운영 배포를 완료했습니다. 재킷을 추가하게 되면 정적 자산 허용 목록·복사·하위 경로 로딩 검증을 함께 갱신합니다.

README·인계 문서만 바뀌어도 현재 workflow는 `main` 푸시에 실행됩니다. 이 workflow는 Workers나 운영 D1을 변경하지 않으며 문서 변경에 Workers 재배포·DB migration을 추가하지 않습니다.

공식 참고: [GitHub Pages custom workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages), [GitHub Pages REST API](https://docs.github.com/en/rest/pages/pages).
