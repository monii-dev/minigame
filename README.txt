ARCADE v2.2

압축을 풀고 폴더 전체를 GitHub Pages에 배포하거나 로컬 HTTP 서버로 실행하세요.
로컬: 이 폴더에서 python serve.py 8000 실행 후 http://localhost:8000 접속.
file:// 직접 실행은 외부 음원 fetch가 브라우저에 의해 차단될 수 있습니다.

게임 추가 방법
1. games/내부명/ 폴더를 만들고 index.html, favicon.svg, content.js를 넣습니다.
2. 루트 plan.js에 "표시할 게임명": "내부명"을 추가합니다.
3. content.js에는 window.ARCADE_CONTENT = { color, iconBackground, description, players: { min, max }, ai, genre, voice } 형식의 정보를 작성합니다.
   ai는 AI 참가자 지원 여부입니다(일반 게임 NPC는 제외).
   게임의 favicon은 <link rel="icon" type="image/svg+xml" href="./favicon.svg">로 연결합니다.
4. 홈 버튼은 URLSearchParams(location.search).get('back')으로 돌아갈 주소를 읽습니다. 기존 게임의 홈 버튼 코드를 재사용하세요. 값이 없거나 허용되지 않는 URL이면 비활성화됩니다. http/https 및 로컬 파일에서의 file 주소를 지원합니다.
   오락실에서 게임을 열 때 사이트 내 메인 index.html의 경로를 back으로 전달합니다(로컬 파일은 ../../index.html).

게임 버전: Ocean ABYSS v14.6, WINK MAFIA v3.3, DRAW TALK v1.6, BUMPER ARENA ROOM v17.
게임 로직, 기존 종료/방 나가기 기능 유지. 멀티플레이/음성은 인터넷 및 HTTPS 환경 권장.

메인 화면: 고정 다크 테마, 전체 화면 반응형 게임 카드. 게임 로직은 유지합니다.

게임 주소: games/내부명/index.html 직접 연결. 방 코드는 ?room=방코드, 홈 이동은 back 인자로 처리합니다. 정적 호스팅에서 별도 주소 변환 없이 실행합니다.

공용 음원: shared/audio/bgm 및 shared/audio/sfx에 원본 MP3/WAV를 저장합니다. 게임의 음원 경로는 ../../shared/audio/... 입니다. manifest.json에 원본 SHA-256 및 크기를 기록했습니다. 같은 음원이 필요하면 기존 파일을 참조하세요. GLB 및 기타 게임 전용 데이터는 변경하지 않았습니다.

[v1.8] BUMPER ARENA ROOM v10 추가. 1~8명(최소 차량 2대, AI 포함 최대 8대). 메뉴 음악은 Ocean ABYSS 공용 파일 재사용, 12개 신규 음원 공용 폴더에 저장. 브라우저에서 HTTP(S) 사용 권장. /games/bumper-arena/index.html?room=ABC234 지원.

[v1.9] BUMPER ARENA ROOM v17로 교체. 기존 공용 음원 13개 재사용, 주소 및 홈 연동 유지.

[v2.1] 짧은 주소 기능 제거. 일반 파일 경로 사용. 기존 게임과 공용 음원 유지.

[v2.2] voice:true 게임은 마이크 필수. ARCADE 카드 및 게임 직접 주소/초대 링크에서 마이크 권한을 확인하고, 거부 시 실행/방 참가를 차단합니다. DRAW TALK과 WINK MAFIA는 모든 실제 참가자의 마이크 준비 후 게임 시작 가능합니다. 권한 확인용 스트림은 즉시 종료합니다. HTTPS 또는 localhost 필요.

[v2.2] 오디오 복구: 범퍼카 탈락 음성 Web Audio 실패 시 독립 HTMLAudio로 순차 재생, 권한 차단 시 다음 입력에서 재시도. 물고기 게임 음원 로드 실패 복구, 마피아 효과음 지연 허용 및 음성 재개, DRAW TALK 음성 재개.
