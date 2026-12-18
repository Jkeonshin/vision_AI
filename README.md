# 비전 AI 실습 안내

2026.11.30 – 12.16 · 교재 01~13일차 · Python 3.12.16

Cursor에서 이 폴더를 열고 아래 표에서 파일을 선택한 뒤 Run Python File로 실행한다. 맥미니에서 확인한 인터프리터는 `/opt/anaconda3/envs/safety/bin/python`이다. 11일차 이후에는 NumPy, Pillow, Matplotlib, OpenCV를 사용한다.

- 7~8일차는 강사 자료와 교재로 보완했다. 예전 day12·13·14 실습 코드는 각각 day11·12·13으로 정리했다. 이전 day14 스냅샷은 ../data/snapshots/day14에 있다.
- instructor에는 강사 원본 10개를 보관했다. 실행은 day 폴더의 정리본을 쓴다. 기존 data, day11/data, access_analyzer/data는 원본 보관용이다. 이미지 실습은 ../data의 사진을 우선 사용하고, 없는 사진은 inputs에서 읽는다. 로그 실습은 inputs의 사본을 사용한다.
- runs/일차/파일명 아래 console.txt와 output.png는 자동 실행 당시의 출력과 그 출력을 브라우저에 표시한 캡처다. 재실행하면 실습 산출물이 바뀔 수 있다. day08/practice03은 매번 3건씩 누적한다.
- day13/zone_tool.py는 마우스로 영역을 지정한다. 교재 좌표 재현 명령은 `/opt/anaconda3/envs/safety/bin/python day13/zone_tool.py --demo`다.
- 검증은 입력 예시와 고정 좌표를 썼다. GUI 드래그, Cursor Tab·Chat·Inline Edit은 검증하지 않았다. 일차별 주의사항은 아래에 표시했다.
- 1~4일차 원본 강의 PDF는 확보하지 못했다. 이 부분은 기존 코드, 강사 파일과 1주차 매뉴얼을 참고했다. 5~13일차 쪽수는 각 PDF의 첫 장부터 센다.
- 예시 사용 범위는 6일차 이벤트, 8일차 오류·누적 CSV, 9일차 통합 로그 일부, 10일차 점수다. 외부 전송이나 Git 제출은 하지 않았다.


## 데이터와 결과 위치

Cursor에서 work.code-workspace를 열면 work와 공용 data가 함께 보인다. 아래 경로는 workspace 기준이다.

| 위치 | 내용 |
|---|---|
| data/ | 주야간 CCTV, 반전 카메라와 비교용 원본 |
| data/events/ | 이벤트 CSV와 JSON |
| data/evidence/ | 증거 이미지와 탐지 영역 |
| data/snapshots/ | 카메라 스냅샷 |
| data/zones/ | 구역 설정과 주야간 이미지, 비교 시트 |
| data/inspections/ | 기존 점검 결과 |
| work/runs/ | 실행 당시 콘솔과 화면 기록, 기타 실습 결과 |

각 분류 바로 아래는 이전에 저장한 파일이다. 새 결과는 일차와 실습 이름으로 구분한다. 예를 들어 day13/test7.py는 data/zones/day13/test7/zonenight.png를 쓰고 test6의 결과는 건드리지 않는다.

## 01 · 11.30 · 첫 프로그램과 자료형

input은 숫자를 입력해도 문자열을 돌려준다. 계산할 값만 int로 바꾸고 사번은 앞자리 0을 보존한다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 시작 안내 화면 | [start_message.py](day01/start_message.py) | — | [출력](runs/day01/start_message/console.txt) |
| 작업자 정보 출력 | [worker_info.py](day01/worker_info.py) | — | [출력](runs/day01/worker_info/console.txt) |
| 네 가지 자료형 | [four_types.py](day01/four_types.py) | — | [출력](runs/day01/four_types/console.txt) |
| 문자열을 숫자로 변환 | [input_to_number.py](day01/input_to_number.py) | — | [출력](runs/day01/input_to_number/console.txt) |
| 평균과 최댓값 | [score_processing.py](day01/score_processing.py) | — | [출력](runs/day01/score_processing/console.txt) |
| 입력 전후의 자료형 | [test.py](day01/test.py) | — | [출력](runs/day01/test/console.txt) |

## 02 · 12.01 · 연산자와 문자열

strip으로 양끝 공백을 지우고 대소문자를 맞춘다. 점수가 높을수록 좋은지 나쁜지 먼저 확인한다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 작업자 나이와 형 변환 | [test.py](day02/test.py) | — | [출력](runs/day02/test/console.txt) |
| 안전 점수 계산 | [test2.py](day02/test2.py) | — | [출력](runs/day02/test2/console.txt) |
| 임계값 비교 | [test3.py](day02/test3.py) | — | [출력](runs/day02/test3/console.txt) |
| 작업 가능 조건 | [test4.py](day02/test4.py) | — | [출력](runs/day02/test4/console.txt) |
| 경보 메시지 | [alert_messages.py](day02/alert_messages.py) | — | [출력](runs/day02/alert_messages/console.txt) |
| 시간 문자열 분리 | [test5.py](day02/test5.py) | — | [출력](runs/day02/test5/console.txt) |
| 공백으로 나누기 | [test6.py](day02/test6.py) | — | [출력](runs/day02/test6/console.txt) |
| 시각과 로그 슬라이싱 | [slice_time.py](day02/slice_time.py) | — | [출력](runs/day02/slice_time/console.txt) |
| 입력 정규화 | [normalize.py](day02/normalize.py) | — | [출력](runs/day02/normalize/console.txt) |

## 03 · 12.02 · 조건문과 판정 순서

if와 elif는 처음 참이 된 분기만 실행한다. 기준값과 바로 아래 값을 넣어 누락된 구간을 찾는다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 로그 한 줄 분리 | [test.py](day03/test.py) | — | [출력](runs/day03/test/console.txt) |
| 문자열 검색 | [test2.py](day03/test2.py) | — | [출력](runs/day03/test2/console.txt) |
| 안전과 위험 구분 | [test3.py](day03/test3.py) | — | [출력](runs/day03/test3/console.txt) |
| 점수 등급 분류 | [test4.py](day03/test4.py) | — | [출력](runs/day03/test4/console.txt) |
| 시간과 점수 범위 | [test5.py](day03/test5.py) | — | [출력](runs/day03/test5/console.txt) |
| 보호구 세 가지 검사 | [test6.py](day03/test6.py) | — | [출력](runs/day03/test6/console.txt) |
| 명단과 구역 검색 | [test7.py](day03/test7.py) | — | [출력](runs/day03/test7/console.txt) |
| 조건부 표현식 | [test8.py](day03/test8.py) | — | [출력](runs/day03/test8/console.txt) |
| 이름·카메라·점수 검증 | [test9.py](day03/test9.py) | — | [출력](runs/day03/test9/console.txt) |
| 출입 허가와 거부 | [test10.py](day03/test10.py) | — | [출력](runs/day03/test10/console.txt) |
| 위험 점수 5단계 | [test11.py](day03/test11.py) | — | [출력](runs/day03/test11/console.txt) |
| 이벤트별 조치 | [test12.py](day03/test12.py) | — | [출력](runs/day03/test12/console.txt) |
| 시간대별 가중치 | [test13.py](day03/test13.py) | — | [출력](runs/day03/test13/console.txt) |
| 출입 거부 사유 | [test14.py](day03/test14.py) | — | [출력](runs/day03/test14/console.txt) |
| 거부 사유 우선순위 | [test15.py](day03/test15.py) | — | [출력](runs/day03/test15/console.txt) |
| 고위험 구역 분기 | [test16.py](day03/test16.py) | — | [출력](runs/day03/test16/console.txt) |
| 등급별 메시지 | [grade.py](day03/grade.py) | — | [출력](runs/day03/grade/console.txt) |

## 04 · 12.03 · 반복문과 연속 탐지

전체 횟수와 연속 횟수는 다르다. 정상 프레임이 나오면 연속 횟수만 0으로 돌린다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 명단과 점수 순회 | [test1.py](day04/test1.py) | — | [출력](runs/day04/test1/console.txt) |
| 반복과 카운트다운 | [test2.py](day04/test2.py) | — | [출력](runs/day04/test2/console.txt) |
| 종료 명령과 누적 점수 | [test3.py](day04/test3.py) | — | [출력](runs/day04/test3/console.txt) |
| 위험 발생 시 반복 중지 | [test4.py](day04/test4.py) | — | [출력](runs/day04/test4/console.txt) |
| 빈 기록 건너뛰기 | [test5.py](day04/test5.py) | — | [출력](runs/day04/test5/console.txt) |
| 카메라와 작업자 조합 | [test6.py](day04/test6.py) | — | [출력](runs/day04/test6/console.txt) |
| 보호구 착용 인원 | [test7.py](day04/test7.py) | — | [출력](runs/day04/test7/console.txt) |
| 작업자 번호 붙이기 | [test8.py](day04/test8.py) | — | [출력](runs/day04/test8/console.txt) |
| 이름과 점수 연결 | [test9.py](day04/test9.py) | — | [출력](runs/day04/test9/console.txt) |
| 입장 시각과 보호구 | [test10.py](day04/test10.py) | — | [출력](runs/day04/test10/console.txt) |
| 카메라별 발생 건수 | [test11.py](day04/test11.py) | — | [출력](runs/day04/test11/console.txt) |
| 시간대별 경보 기준 | [test12.py](day04/test12.py) | — | [출력](runs/day04/test12/console.txt) |
| 시간별 점수와 최고점 | [test13.py](day04/test13.py) | — | [출력](runs/day04/test13/console.txt) |
| 연속 미착용 알림 | [test14.py](day04/test14.py) | — | [출력](runs/day04/test14/console.txt) |

## 05 · 12.04 · 리스트와 튜플

필터링한 뒤에는 남은 목록을 세어야 한다. 정렬 전 순서가 필요하면 sorted로 새 목록을 만든다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 작업자 명단 다루기 | [exam_01.py](day05/exam_01.py) | 5 | [출력](runs/day05/exam_01/console.txt) |
| 최근 이벤트 5건 추출 | [exam_02.py](day05/exam_02.py) | 7 | [출력](runs/day05/exam_02/console.txt) |
| 등록 명단 검색 | [exam_03.py](day05/exam_03.py) | 9 | [출력](runs/day05/exam_03/console.txt) |
| 이벤트 대기열 | [exam_04.py](day05/exam_04.py) | 11 | [출력](runs/day05/exam_04/console.txt) |
| 안전하게 삭제하기 | [exam_05.py](day05/exam_05.py) | 13 | [출력](runs/day05/exam_05/console.txt) |
| 검색 메서드 활용 | [exam_06.py](day05/exam_06.py) | 15 | [출력](runs/day05/exam_06/console.txt) |
| 점수 정렬 | [exam_07.py](day05/exam_07.py) | 17 | [출력](runs/day05/exam_07/console.txt) |
| 70점 이상 추출 | [exam_08.py](day05/exam_08.py) | 19 | [출력](runs/day05/exam_08/console.txt) |
| 카메라와 시간 매트릭스 | [exam_09.py](day05/exam_09.py) | 21 | [출력](runs/day05/exam_09/console.txt) |
| 참조와 복사 | [exam_10.py](day05/exam_10.py) | 23 | [출력](runs/day05/exam_10/console.txt) |
| 관심 영역의 네 꼭짓점 | [exam_11.py](day05/exam_11.py) | 26 | [출력](runs/day05/exam_11/console.txt) |
| 튜플 언패킹 | [exam_12.py](day05/exam_12.py) | 28 | [출력](runs/day05/exam_12/console.txt) |
| 이벤트 정렬과 삭제 | [exam_13.py](day05/exam_13.py) | 29 | [출력](runs/day05/exam_13/console.txt) |
| 위험구역 안의 작업자 | [exam_14.py](day05/exam_14.py) | 30 | [출력](runs/day05/exam_14/console.txt) |

## 06 · 12.07 · 딕셔너리와 집합

필수 장비 집합에서 착용 집합을 빼면 빠진 장비가 남는다. 사람 수와 장비 수를 따로 센다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 작업자 정보 만들기 | [test01.py](day06/test01.py) | 5 | [출력](runs/day06/test01/console.txt) |
| 정보 수정과 만료 | [test02.py](day06/test02.py) | 7 | [출력](runs/day06/test02/console.txt) |
| 기본값으로 조회 | [test03.py](day06/test03.py) | 9 | [출력](runs/day06/test03/console.txt) |
| 카메라별 누적 | [test04.py](day06/test04.py) | 11 | [출력](runs/day06/test04/console.txt) |
| 작업자 정보 순회 | [test05.py](day06/test05.py) | 13 | [출력](runs/day06/test05/console.txt) |
| 보호구·시각·위치 통합 | [test06.py](day06/test06.py) | 16 | [출력](runs/day06/test06/console.txt) |
| 이름과 점수 변환 | [test07.py](day06/test07.py) | 18 | [출력](runs/day06/test07/console.txt) |
| 중복과 교집합 | [test08.py](day06/test08.py) | 21 | [출력](runs/day06/test08/console.txt) |
| 자료구조 선택 | [test09.py](day06/test09.py) | 25 | [출력](runs/day06/test09/console.txt) |
| 보호구 점검 시스템 | [test10.py](day06/test10.py) | 26 | [출력](runs/day06/test10/console.txt) |
| 카메라와 시간대 통계 | [test11.py](day06/test11.py) | 27 | [출력](runs/day06/test11/console.txt) |
| 출입과 체류 관리 | [test12.py](day06/test12.py) | 28 | [출력](runs/day06/test12/console.txt) |
| 이벤트 일일 요약 | [event_records.py](day06/event_records.py) | 29 | [출력](runs/day06/event_records/console.txt) |

## 07 · 12.08 · 함수 설계

print는 화면에 표시하고 return은 호출한 코드에 값을 넘긴다. 반환값을 다음 함수의 입력으로 연결한다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 첫 함수 만들기 | [exam01.py](day07/exam01.py) | 6 | [출력](runs/day07/exam01/console.txt) |
| 위험 점수 계산 | [exam02.py](day07/exam02.py) | 8 | [출력](runs/day07/exam02/console.txt) |
| 판정 결과 반환 | [exam03.py](day07/exam03.py) | 10 | [출력](runs/day07/exam03/console.txt) |
| 출력 전용 함수 | [exam04.py](day07/exam04.py) | 12 | [출력](runs/day07/exam04/console.txt) |
| 반복 판정 분리 | [exam05.py](day07/exam05.py) | 14 | [출력](runs/day07/exam05/console.txt) |
| 기본 매개변수 | [exam06.py](day07/exam06.py) | 16 | [출력](runs/day07/exam06/console.txt) |
| 키워드 인수 | [exam07.py](day07/exam07.py) | 18 | [출력](runs/day07/exam07/console.txt) |
| 가변 인수 | [exam08.py](day07/exam08.py) | 20 | [출력](runs/day07/exam08/console.txt) |
| 평균·최대·최소 반환 | [exam09.py](day07/exam09.py) | 22 | [출력](runs/day07/exam09/console.txt) |
| 변수의 범위 | [exam10.py](day07/exam10.py) | 24 | [출력](runs/day07/exam10/console.txt) |
| 함수 설명문 | [exam11.py](day07/exam11.py) | 26 | [출력](runs/day07/exam11/console.txt) |
| 람다로 정렬 | [exam12.py](day07/exam12.py) | 28 | [출력](runs/day07/exam12/console.txt) |
| 순수 함수로 변경 | [practice01.py](day07/practice01.py) | 31 | [출력](runs/day07/practice01/console.txt) |
| 점검에서 알림까지 | [practice02.py](day07/practice02.py) | 32 | [출력](runs/day07/practice02/console.txt) |
| 점수 판정 함수 연결 | [practice03.py](day07/practice03.py) | 33 | [출력](runs/day07/practice03/console.txt) |
| 카메라별 연속 알림 | [practice04.py](day07/practice04.py) | 34 | [출력](runs/day07/practice04/console.txt) |

## 08 · 12.09 · 모듈과 파일 처리

CSV 헤더는 처음에 한 번만 쓴다. 점수 오류는 행별로 처리하고 잘못된 원문을 함께 남긴다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 거리 계산 | [exam01.py](day08/exam01.py) | 6 | [출력](runs/day08/exam01/console.txt) |
| 난수로 모의 기록 만들기 | [exam02.py](day08/exam02.py) | 8 | [출력](runs/day08/exam02/console.txt) |
| 근무 시간 계산 | [exam03.py](day08/exam03.py) | 10 | [출력](runs/day08/exam03/console.txt) |
| 결과 폴더 준비 | [exam04.py](day08/exam04.py) | 12 | [출력](runs/day08/exam04/console.txt) |
| 모듈 가져오기 | [exam05.py](day08/exam05.py) | 15 | [출력](runs/day08/exam05/console.txt) |
| 오류가 있는 입력 처리 | [exam06.py](day08/exam06.py) | 19 | [출력](runs/day08/exam06/console.txt) |
| 메모 저장과 읽기 | [exam07.py](day08/exam07.py) | 23 | [출력](runs/day08/exam07/console.txt) |
| 인코딩과 파일 예외 | [exam08.py](day08/exam08.py) | 26 | [출력](runs/day08/exam08/console.txt) |
| CSV 쓰기와 읽기 | [exam09.py](day08/exam09.py) | 29 | [출력](runs/day08/exam09/console.txt) |
| 이벤트 표준 6열 | [exam10.py](day08/exam10.py) | 31 | [출력](runs/day08/exam10/console.txt) |
| 이벤트 10건 생성 | [practice01.py](day08/practice01.py) | 32 | [출력](runs/day08/practice01/console.txt) |
| 오류 행 점검 보고서 | [practice02.py](day08/practice02.py) | 33 | [출력](runs/day08/practice02/console.txt) |
| 헤더 한 번만 쓰기 | [practice03.py](day08/practice03.py) | 34 | [출력](runs/day08/practice03/console.txt) |
| 오전·오후 일일 요약 | [note_day08.py](day08/note_day08.py) | 35 | [출력](runs/day08/note_day08/console.txt) |
| 판정 모듈 자체 검사 | [safety_utils.py](day08/safety_utils.py) | — | [출력](runs/day08/safety_utils/console.txt) |
| 이벤트 저장소 자체 검사 | [event_store.py](day08/event_store.py) | — | [출력](runs/day08/event_store/console.txt) |

## 09 · 12.10 · JSON과 로그 분석

문자열에 WARN이 들어 있는 줄과 정상적으로 파싱한 경고 수는 다를 수 있다. 누락된 퇴장을 0분으로 바꾸지 않는다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 한글 JSON 저장과 읽기 | [exam01.py](day09/exam01.py) | 7 | [출력](runs/day09/exam01/console.txt) |
| 중첩 설정 조회 | [exam02.py](day09/exam02.py) | 10 | [출력](runs/day09/exam02/console.txt) |
| 수정한 설정 따로 저장 | [tune.py](day09/tune.py) | 11 | [출력](runs/day09/tune/console.txt) |
| CSV와 JSON 변환 | [exam03.py](day09/exam03.py) | 13 | [출력](runs/day09/exam03/console.txt) |
| 로그 한 줄 파싱 | [exam04.py](day09/exam04.py) | 16 | [출력](runs/day09/exam04/console.txt) |
| 경고 문자열 검색 | [exam05.py](day09/exam05.py) | 18 | [출력](runs/day09/exam05/console.txt) |
| 깨진 줄 분리 | [exam06.py](day09/exam06.py) | 20 | [출력](runs/day09/exam06/console.txt) |
| 시간대별 경고 분석 | [exam07.py](day09/exam07.py) | 22 | [출력](runs/day09/exam07/console.txt) |
| 날짜별 로그 통합 | [merge_logs.py](day09/merge_logs.py) | 24 | [출력](runs/day09/merge_logs/console.txt) |
| 일일 로그 요약 | [practice01.py](day09/practice01.py) | 27 | [출력](runs/day09/practice01/console.txt) |
| 구역별 경보 기준 실험 | [practice02.py](day09/practice02.py) | 28 | [출력](runs/day09/practice02/console.txt) |
| 체류 시간과 퇴장 누락 | [practice03.py](day09/practice03.py) | 29 | [출력](runs/day09/practice03/console.txt) |
| 출입 기록 분석기 | [access_analyzer.py](day09/access_analyzer.py) | 30 | [출력](runs/day09/access_analyzer/console.txt) |

## 10 · 12.11 · AI 협업과 디버깅

작은 입력으로 먼저 검증한다. 예외가 사라져도 열 이름, 비교 자료형, 경계값이 맞는지 따로 확인한다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 구역별 입장 건수 | [01_check_code.py](day10/01_check_code.py) | 7 | [출력](runs/day10/01_check_code/console.txt) |
| 조건별 로그 필터 | [02_check_code.py](day10/02_check_code.py) | 10 | [출력](runs/day10/02_check_code/console.txt) |
| 사번과 이름 연결 | [03_entry.py](day10/03_entry.py) | 14 | [출력](runs/day10/03_entry/console.txt) |
| 문자열 점수 비교 오류 | [04_scores.py](day10/04_scores.py) | 16 | [출력](runs/day10/04_scores/console.txt) |
| 알림 함수 경계값 | [exam03.py](day10/exam03.py) | 20 | [출력](runs/day10/exam03/console.txt) |
| Cursor 변경 검토 | [06_cursor_steps.md](day10/06_cursor_steps.md) | 25 | 직접 확인 |
| 깨진 로그 디버깅 | [practice01.py](day10/practice01.py) | 27 | [출력](runs/day10/practice01/console.txt) |
| 시간대별 집계 테스트 | [practice02.py](day10/practice02.py) | 28 | [출력](runs/day10/practice02/console.txt) |
| 작업자별 총 체류 시간 | [practice03.py](day10/practice03.py) | 29 | [출력](runs/day10/practice03/console.txt) |
| 자격 만료 알림 | [practice04.py](day10/practice04.py) | — | [출력](runs/day10/practice04/console.txt) |
| CSV 입장 건수 | [exam01.py](day10/exam01.py) | — | [출력](runs/day10/exam01/console.txt) |
| 필터 함수 비교 | [exam02.py](day10/exam02.py) | — | [출력](runs/day10/exam02/console.txt) |
| 분석기 기본판 | [access_analyzer.py](day10/access_analyzer.py) | — | [출력](runs/day10/access_analyzer/console.txt) |

## 11 · 12.14 · NumPy 배열

행은 세로, 열은 가로다. 슬라이스가 원본과 메모리를 공유하므로 그림을 덧그리기 전 copy로 분리한다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 배열의 네 가지 속성 | [test1.py](day11/test1.py) | 10 | [출력](runs/day11/test1/console.txt) |
| 자료형과 범위 | [test2.py](day11/test2.py) | 13 | [출력](runs/day11/test2/console.txt) |
| 캔버스 저장 | [test3.py](day11/test3.py) | 18 | [출력](runs/day11/test3/console.txt) |
| 시간대별 슬라이싱 | [test4.py](day11/test4.py) | 22 | [출력](runs/day11/test4/console.txt) |
| 뷰와 복사 | [test5.py](day11/test5.py) | 24 | [출력](runs/day11/test5/console.txt) |
| 행·열·부분표 | [test6.py](day11/test6.py) | 28 | [출력](runs/day11/test6/console.txt) |
| 시간대별 위반 보고서 | [test7.py](day11/test7.py) | 29 | [출력](runs/day11/test7/console.txt) |
| 작업자 점수표 | [test8.py](day11/test8.py) | 31 | [출력](runs/day11/test8/console.txt) |
| 구역별 주간 위반 | [test9.py](day11/test9.py) | 33 | [출력](runs/day11/test9/console.txt) |
| 안전 표지판 만들기 | [test10.py](day11/test10.py) | 35 | [출력](runs/day11/test10/console.txt) |
| 숫자로 그린 흑백 CCTV | [test11.py](day11/test11.py) | 37 | [출력](runs/day11/test11/console.txt) |

## 12 · 12.15 · 이미지를 배열로 다루기

uint8의 최대값은 255다. 실수로 계산한 다음 clip으로 범위를 제한하고 마지막에 uint8로 바꾼다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 두 주의 위반 건수 | [test1.py](day12/test1.py) | 7 | [출력](runs/day12/test1/console.txt) |
| 야간 밝기 보정 | [test2.py](day12/test2.py) | 8 | [출력](runs/day12/test2/console.txt) |
| 구역과 요일별 집계 | [test3.py](day12/test3.py) | 14 | [출력](runs/day12/test3/console.txt) |
| 가중치 적용 | [test4.py](day12/test4.py) | 15 | [출력](runs/day12/test4/console.txt) |
| 탐지 결과 필터링 | [test5.py](day12/test5.py) | 21 | [출력](runs/day12/test5/console.txt) |
| 주간 사진의 배열 | [test6.py](day12/test6.py) | 28 | [출력](runs/day12/test6/console.txt) |
| 소음 센서 점검 | [test7.py](day12/test7.py) | 29 | [출력](runs/day12/test7/console.txt) |
| 카메라 4대 밝기 | [test8.py](day12/test8.py) | 31 | [출력](runs/day12/test8/console.txt) |
| 위험구역 침입 판정 | [test9.py](day12/test9.py) | 33 | [출력](runs/day12/test9/console.txt) |
| 밝은 픽셀 기준값 실험 | [test10.py](day12/test10.py) | 35 | [출력](runs/day12/test10/console.txt) |
| 야간 CCTV 관제 노트 | [test11.py](day12/test11.py) | 37 | [출력](runs/day12/test11/console.txt) |

## 13 · 12.16 · 좌표 변환과 관심 영역

좌표는 (x, y), 배열은 [y, x] 순서다. 오른쪽과 아래 끝은 슬라이스에서 빠진다. 카메라 각도가 바뀌면 구역을 다시 잡는다.

| 실습 | 정리본 | 교재 PDF | 실행 기록 |
|---|---|---|---|
| 카메라 사진 점검 | [test1.py](day13/test1.py) | 8 | [출력](runs/day13/test1/console.txt) |
| 좌표와 픽셀 추출 | [test2.py](day13/test2.py) | 14 | [출력](runs/day13/test2/console.txt) |
| 변형한 화면의 위치 | [test3.py](day13/test3.py) | 21 | [출력](runs/day13/test3/console.txt) |
| 주야간 구역 통계 | [test7.py](day13/test7.py) | 27 | [출력](runs/day13/test7/console.txt) |
| 설정 파일로 좌표 복원 | [restore.py](day13/restore.py) | 28 | [출력](runs/day13/restore/console.txt) |
| 점검 지점 좌표 검사 | [test8.py](day13/test8.py) | 29 | [출력](runs/day13/test8/console.txt) |
| 카메라 방향 보정 | [test9.py](day13/test9.py) | 31 | [출력](runs/day13/test9/console.txt) |
| 구역 확대 시트 | [test10.py](day13/test10.py) | 33 | [출력](runs/day13/test10/console.txt) |
| 탐지 좌표 복원과 침범 판정 | [test11.py](day13/test11.py) | 35 | [출력](runs/day13/test11/console.txt) |
| 탐지 좌표 풀이와 결과 그림 | [practice04.py](day13/practice04.py) | 35 | [출력](runs/day13/practice04/console.txt) · [판정 그림](../data/evidence/day13/practice04/inspection_result.png) |
| 영역 추출과 기록 | [zone_tool.py](day13/zone_tool.py) | 37 | [출력](runs/day13/zone_tool/console.txt) |
| 마우스 선택 기초 | [test4.py](day13/test4.py) | — | [출력](runs/day13/test4/console.txt) |
| 탐지 신뢰도 복습 | [test5.py](day13/test5.py) | — | [출력](runs/day13/test5/console.txt) |
| 주야간 통계 복습 | [test6.py](day13/test6.py) | — | [출력](runs/day13/test6/console.txt) |

## 확인할 점

- day04/test14 · 20프레임 중 X는 6번이다. 7~9번이 연속이므로 9번에서 한 번만 알린다.
- day05/exam_13 · 정상 이벤트를 제외한 뒤 2건이 남고 그중 CAM01은 1건이다.
- day06/test10 · 팀별로는 사람을 한 번씩만 세고, 장비별로는 누락된 항목을 모두 센다.
- day06/event_records · 처음 다섯 행은 교재의 출력 조건을 검토하기 위해 구성한 예시다.
- day08/practice02 · raw_log.csv는 교재 설명을 바탕으로 만든 예시다. 7건 중 유효한 5건의 합계 309를 5로 나누면 61.8이다.
- day08/practice03 · 예시 3건을 두 번 추가했다. 전체 행은 3건에서 6건으로 늘어도 헤더는 한 줄이다.
- day08/note_day08 · 두 묶음의 난수 시드를 각각 1과 2로 고정했다. 총 12건 중 위반 8건이며 최고 점수는 87이다.
- day09/merge_logs · 날짜별 원본이 없어 12월 3일 수업 로그에 12월 4일 예시 한 줄을 더했다. 27건은 이 조합의 결과다.
- day09/access_analyzer · 한 번의 입장에서 여러 위반이 나올 수 있다. 입장 13건과 위반 18건은 서로 다른 단위다.
- day10/04_scores · 점수는 비교 전에 정수로 바꾼다. 교재의 원본 점수 파일을 찾지 못해 예시 점수로 경계값을 검사했다.
- day12/test11 · 구역 안 120개 + 밖 2,888개 = 전체 3,008개다. 마스크가 참인 픽셀의 수는 사람 수와 다르다.
- day13/test11 · 질문  ·  발이라는 걸 어떻게 알까?  이 코드는 사람 박스 아래쪽 중앙을 발 위치로 가정한다. 가림이나 화면 잘림이 있으면 틀릴 수 있다. 발목 위치가 필요하면 자세 추정 모델의 관절 좌표를 확인한다.
- day13/zone_tool · 교재 좌표로 --demo 실행. 야간 평균은 교재 36.9, 이 환경 37.3이다. 원인은 확정하지 못했다. 같은 원본과 변환 순서인지 비교할 때 표준편차와 좌표도 함께 확인한다.
- day13/test3 · 확대 후 안전모의 첫 채널 값은 교재 예시 246, 이 실행에서는 247이다. 좌표 복원과 픽셀값 일치는 별도로 검사한다.
- day13/test1 · missing.png는 읽기 실패 경로를 검증하는 입력이다. 저장한 사진 두 장을 다시 읽었을 때 원본과 일치해야 한다.
- day13/test4 · 마우스 대신 2배 화면에서 (360, 260, 260, 190)을 입력했다. 앞 두 값은 시작점, 뒤 두 값은 폭과 높이다.
- day13/test6 · 마우스 대신 2배 화면에서 (360, 260, 260, 190)을 입력했다. 앞 두 값은 시작점, 뒤 두 값은 폭과 높이다.
- day13/test7 · 마우스 대신 2배 화면에서 (360, 260, 260, 190)을 입력했다. 앞 두 값은 시작점, 뒤 두 값은 폭과 높이다.
