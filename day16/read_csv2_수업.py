# 12월 21일 오전 수업 · workspace 폴더 기준
# 01. CSV를 표로 읽고 크기 확인하기
from pathlib import Path
import pandas as pd # 표를 다루는 라이브러리
import numpy as np # 오전 예제의 import 유지
path = Path(__file__).resolve().parent / "data/events_raw.csv" # day16 기준 원본 파일
raw = pd.read_csv(path, encoding='utf-8-sig') # 자료형 자동 판단
df = pd.read_csv(path, encoding='utf-8-sig', dtype={'작업자번호': 'string'}) # 앞의 0 보존
rows, cols = df.shape # 행 수가 먼저, 열 수가 다음
print(rows, cols) # 행과 열 개수 출력
# 출력 결과
# 128 7
# 128건의 기록에 항목이 7개씩 있다. shape의 순서는 (행, 열)이다.

# 02. 맨 위 1줄 출력하기
print(df.head(1)) # 첫 번째 행의 모든 열 보기
# 출력 결과
#    이벤트ID                 발생시각   구역       유형 작업자번호   신뢰도            사진
# 0  E0001  2026-11-02 06:17:24  A구역  위험구역 침범  0055  0.93  cctv_day.png
# 왼쪽 0은 첫 행의 인덱스다. E0001은 이벤트ID이고 0055는 작업자번호다.

# 03. 첫 번째 행에서 값 1개만 출력하기
print(df.loc[0, '작업자번호']) # 인덱스 0의 작업자번호 한 칸
# 출력 결과
# 0055
# 표가 필요할 때는 head(1), 특정 값 하나만 필요할 때는 loc[행 이름, 열 이름]을 쓴다.

# 04. 열 이름 전부 확인하기
print(df.columns.tolist()) # 열 이름을 목록으로 변환
# 출력 결과
# ['이벤트ID', '발생시각', '구역', '유형', '작업자번호', '신뢰도', '사진']
# list(df.columns)도 같은 결과다. 이 표에서는 발생시각이 정확한 열 이름이다.

# 05. 앞 3줄과 뒤 2줄만 출력하기
cols = ['이벤트ID', '발생시각', '구역', '유형'] # 볼 열 네 개
print(df[cols].head(3)) # 맨 위 세 행
print(df[cols].tail(2)) # 맨 아래 두 행
# 출력 결과
#    이벤트ID                 발생시각   구역       유형
# 0  E0001  2026-11-02 06:17:24  A구역  위험구역 침범
# 1  E0002  2026-11-02 08:03:21  C구역  안전모 미착용
# 2  E0003  2026-11-02 08:10:59  B구역  위험구역 침범
#      이벤트ID                 발생시각   구역       유형
# 126  E0119  2026-11-13 19:42:34  A구역  위험구역 침범
# 127  E0120  2026-11-13 21:28:25  B구역  위험구역 침범
# 괄호 안 숫자가 출력할 행 수다. head()와 tail()은 숫자를 생략하면 각각 5행을 보여준다.

# 06. 무작위로 3줄 뽑기
print(df[cols].sample(3, random_state=42)) # 같은 예시를 다시 보도록 난수 고정
# 출력 결과
#     이벤트ID                 발생시각    구역       유형
# 55  E0054  2026-11-05 15:46:24   B구역  안전모 미착용
# 40  E0039  2026-11-04 13:19:10  A구역   안전모 미착용
# 19  E0019  2026-11-03 09:41:13   NaN  위험구역 침범
# sample은 표 전체에서 무작위로 고른다. 수업처럼 random_state를 빼면 매번 달라질 수 있다.

# 07. 인덱스 시작과 끝 확인하기
print(df.index) # 행 이름의 범위 확인
# 출력 결과
# RangeIndex(start=0, stop=128, step=1)
# stop=128은 포함하지 않는다. 첫 행은 0번이고 마지막은 127번이다.

# 08. 열 하나와 한 열짜리 표 구별하기
print(type(df['구역']), df['구역'].shape) # 한 겹은 Series
print(type(df[['구역']]), df[['구역']].shape) # 두 겹은 DataFrame
# 출력 결과
# <class 'pandas.Series'> (128,)
# <class 'pandas.DataFrame'> (128, 1)
# 한 겹은 값 128개가 이어진 1차원 자료, 두 겹은 128행 1열짜리 표다.

# 09. 작업자번호 앞의 0 지키기
print(raw.loc[0, '작업자번호']) # 자동으로 숫자로 읽은 값
print(df.loc[0, '작업자번호']) # 문자로 읽은 값
# 출력 결과
# 55.0
# 0055
# 계산할 수량과 달리 번호는 앞자리 0도 중요하다. CSV를 읽을 때 문자열로 지정한다.

# 10. 자료형과 빈칸 한눈에 확인하기
df.info() # 열별로 값이 있는 행 수와 자료형 출력
# 출력 결과
# <class 'pandas.DataFrame'>
# RangeIndex: 128 entries, 0 to 127
# Data columns (total 7 columns):
#  #   Column  Non-Null Count  Dtype
# ---  ------  --------------  -----
#  0   이벤트ID   128 non-null    str
#  1   발생시각    127 non-null    str
#  2   구역      124 non-null    str
#  3   유형      126 non-null    str
#  4   작업자번호   76 non-null     string
#  5   신뢰도     125 non-null    str
#  6   사진      126 non-null    str
# dtypes: str(6), string(1)
# memory usage: 7.1 KB
# Non-Null Count는 값이 들어 있는 칸 수다. 작업자번호는 128개 중 76개만 있으므로 52개가 비었다. info()는 직접 출력하므로 print로 감싸면 None도 보인다.

# 11. 서로 다른 ID와 중복 행 세기
print(df['이벤트ID'].nunique()) # 서로 다른 이벤트ID 수
print(df.duplicated().sum()) # 완전히 동일한 행의 첫 번째를 제외한 개수
# 출력 결과
# 120
# 5
# 128행에 ID는 120개다. 모든 열이 같은 중복은 5행이다. ID만 같은 경우도 있어 8행을 한꺼번에 지우면 안 된다.

# 12. 열마다 빈칸 세기
print(df.isna().sum()) # 빈칸을 True로 표시한 뒤 열별로 더하기
# 출력 결과
# 이벤트ID     0
# 발생시각      1
# 구역        4
# 유형        2
# 작업자번호    52
# 신뢰도       3
# 사진        2
# dtype: int64
# 발생시각은 1건, 작업자번호는 52건이 비었다. 같은 행에 여러 빈칸이 있을 수 있다.

# 13. 작업자번호가 빈 기록만 유형별로 세기
print(df.loc[df['작업자번호'].isna(), '유형'].value_counts(dropna=False)) # 유형 빈칸도 포함
# 출력 결과
# 유형
# 위험구역 침범    51
# NaN         1
# Name: count, dtype: int64
# 위험구역 침범 51건과 유형도 비어 있는 1건이 합쳐져 52건이다.

# 14. 문자와 숫자 구별하기
data = 10 # 숫자
data2 = '10' # 문자
print(data2 + 'aaa') # 문자 이어 붙이기
print(pd.to_numeric(data2) + 1) # 숫자로 바꾼 다음 더하기
# 출력 결과
# 10aaa
# 11
# 문자 10 뒤에는 글자를 붙일 수 있다. 숫자로 바꿔야 1을 더해서 11을 얻는다.

# 15. 신뢰도 열 전체를 숫자로 바꾸기
score = pd.to_numeric(df['신뢰도'], errors='coerce') # 숫자로 못 바꾸면 NaN
print(score.count(), score.isna().sum()) # 숫자 개수와 결측 개수
# 출력 결과
# 124 4
# 원본 빈칸 3개에 미측정 1개가 더해져 4개가 빠진다. 숫자 한 개가 아니라 이 열 전체를 score에 담아야 다음 통계를 구할 수 있다.

# 16. 평균·최대·최소·중앙값을 소수 둘째 자리까지 보기
mean_data = score.mean() # 평균
max_data = score.max() # 최댓값
min_data = score.min() # 최솟값
median_data = score.median() # 중앙값
print(f'{mean_data:.2f} {max_data:.2f} {min_data:.2f} {median_data:.2f}') # 소수 두 자리
# 출력 결과
# 2.16 91.00 0.62 0.79
# mean_data는 계산이 끝난 숫자라서 mean_data(2)처럼 호출할 수 없다. 평균이 2.16으로 높아 최댓값 91을 확인해야 한다.

# 17. 기초 통계를 한 번에 출력하기
print(score.describe().round(2)) # 통계값을 소수 둘째 자리로 반올림
# 출력 결과
# count    124.00
# mean       2.16
# std       10.80
# min        0.62
# 25%        0.70
# 50%        0.79
# 75%        0.86
# max       91.00
# Name: 신뢰도, dtype: float64
# count는 유효한 값의 수, std는 표준편차다. 25%, 50%, 75%가 각각 Q1, 중앙값, Q3다.

# 18. IQR로 이상치 후보 찾기
q1 = score.quantile(0.25) # 하위 25% 경계
q2 = score.quantile(0.5) # 중앙값
q3 = score.quantile(0.75) # 하위 75% 경계
IQR = q3 - q1 # 가운데 50%의 폭
lower = q1 - 1.5 * IQR # 하한
upper = q3 + 1.5 * IQR # 상한
print(q1, q2, q3) # 세 경계값
print(round(IQR, 2), round(lower, 2), round(upper, 2)) # 폭과 양쪽 기준
print(score[(score < lower) | (score > upper)].tolist()) # 범위 밖 값 찾기
# 출력 결과
# 0.7 0.79 0.86
# 0.16 0.46 1.1
# [81.0, 91.0]
# 가운데 절반은 0.70~0.86에 있다. 통계 기준 0.46~1.10을 벗어난 81과 91은 확인 대상이다. 신뢰도의 정상 범위 0~1도 별도로 점검한다. 원본 값은 그대로 뒀다.

# 12월 21일 오후 수업 · workspace 폴더 기준
import pandas as pd  # 표 데이터를 다루는 pandas 불러오기

# 기존 read_cv2.py의 CSV 읽기 설정
wrong = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig')  # 자료형 자동 판단
right = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig',
                    dtype={'작업자번호': str})  # 번호를 문자로 읽어 앞의 0 유지

# &는 조건을 모두 만족할 때, |는 하나라도 만족할 때 참
print(wrong['작업자번호'].head(3))  # 자동으로 읽은 번호 3개
print('--------------------')      # 두 결과 구분
print(right['작업자번호'].head(3))  # 문자로 읽은 번호 3개

# 작업자 번호가 0055인 자료를 출력하시오

data=right[right['작업자번호']=='0055']
print(data)

# 0025, 0026, 0040,   0008
#중복제거 
#print(right['작업자번호'].unique().tolist())

#Q 작업자 번호가 0025거나 0040인 자료의 이벤트 Id와 발생시간, 구역, 작업자 번호를 출력하시오 
cond1=(right['작업자번호']=='0025')
cond2=(right['작업자번호']=='0040')
result=right[cond1| cond2][['이벤트ID','발생시각','구역','작업자번호']]
print(result)

#Q 작업자 번호가 0025거나 0040인 자료의 개수는? 
result = (cond1 | cond2).sum()  # True는 1, False는 0으로 처리되어 합산
print(result)

result2 = right[cond1|cond2]
print(result2)

#작업자 번호가 0025인 자료의 갯수 

print((right['작업자번호']=='0025').sum())

data=right[right['작업자번호']=='0025']
print(data)

# 작업자번호가 0025인 자료 



# 13:21 · 강사 채팅 보충 — 위에서 만든 cond1, cond2 사용
# result = (cond1 | cond2).sum()  # True를 1로 세면 5건
# print('자료갯수', result)        # 위에서 이미 출력한 결과
# result2 = len(right[cond1 | cond2])  # 조건에 맞는 표의 행 수도 5건
# print(result2)                      # 강사 채팅처럼 비교용 주석으로 유지

# 13:39경 · 구역별 건수를 직접 세기
print(right['구역'].unique().tolist())  # 중복을 뺀 구역 목록에는 빈칸도 나타난다
print(right['구역'].nunique())          # 빈칸을 제외한 서로 다른 구역 표기 수
area_values = right['구역'].unique().tolist()  # 구역 목록을 변수에 저장
for item in area_values:                       # 구역 표기를 하나씩 꺼낸다
    data_count = (right['구역'] == item).sum()  # 해당 표기와 일치하는 행 수
    print(item, data_count)                    # 빈칸은 == 비교로 셀 수 없다

# 13:41 · 같은 집계를 한 줄로 처리
print(right['구역'].value_counts())  # 빈칸을 제외하고 표기별 건수를 내림차순으로 출력

# 14:04~14:12 · 결측치 찾기
print('-----------------')             # 출력 구분
print(right['작업자번호'].isna())       # 번호가 비어 있는 행만 True
print(right['작업자번호'].isnull())     # isna()와 같은 결과
print(right.isna().sum())              # 열마다 True를 더해 빈칸 수 출력

# 복습 보충 · 교안 PDF 20쪽과 01_read_events.py 참고
print(right['구역'].value_counts(dropna=False))  # 구역이 빈 4건도 집계
empty = right[right['작업자번호'].isna()]         # 번호가 빈 행만 선택
print(empty['유형'].value_counts(dropna=False))  # 위험구역 침범 51건과 유형 누락 1건

# 15:22 · ex_loc2.py 실습
df = right  # 이 파일에서 작업자번호를 문자로 읽어 둔 표를 사용
# print(df.head(3))          # 처음 세 행
# print(df.loc[[0, 1, 2]])  # 인덱스 이름이 0, 1, 2인 행
print(df.loc[0:3, ['이벤트ID', '발생시각', '구역']])  # 끝 라벨 3 포함, 세 열만 선택
print('--------------------')                       # 두 결과 구분
print(df.iloc[0:3])                                  # 위치 0, 1, 2의 모든 열 선택

# 15:24 · 출입구만 남긴 뒤 행 위치와 원래 번호 비교
cols = ["이벤트ID", "구역", "유형"]                   # 필요한 열 세 개
gate = df.loc[df["구역"] == "출입구", cols]           # 출입구 행만 골라 세 열 선택
print(gate.head(3))                                  # 결과의 첫 세 행
print("iloc[0] :", gate.iloc[0]["이벤트ID"])          # 결과의 첫 행
print("loc[3]  :", gate.loc[3]["이벤트ID"])           # 원래 인덱스가 3인 행
print("loc[0]이 있나:", 0 in gate.index)              # 원래 0번 행이 남았는지 확인
print("iloc[0:2] :", len(df.iloc[0:2]), "행")         # 위치 2 제외, 두 행
print("loc[0:2]  :", len(df.loc[0:2]), "행")          # 라벨 2 포함, 세 행

# 15:26 · 열 위치 선택과 head 비교
print(df.iloc[0:3, [0, 1, 2]])  # 첫 세 행에서 첫 세 열만 출력
print('--------------------')  # 결과 구분
print(df.head(3))              # 첫 세 행의 모든 열 출력

# 15:28 · 첫 세 행에서 열 이름으로 선택하기
print(df.head(3)[['이벤트ID', '발생시각']])  # 처음 세 건의 ID와 발생 시각만 출력
print(df.iloc[:3][['이벤트ID', '발생시각']])  # 위치로 첫 세 행을 고른 뒤 같은 두 열 출력

# 15:42 · 인덱스 0~10의 이벤트ID, 구역, 발생시각 추출
print(df.index)  # 행 번호가 어디서 시작하고 얼마씩 증가하는지 확인
r1 = df.loc[:10, ['이벤트ID', '구역', '발생시각']]  # 인덱스 10까지 세 열을 지정한 순서로 선택
print(r1)                                        # 0~10번 총 11행 출력
print('----------------')                        # 결과 구분
print(df.columns.tolist())                       # 원본 열 이름을 순서대로 확인
r2 = df.iloc[0:11, [0, 2, 1]]  # 0~10번 행에서 이벤트ID, 구역, 발생시각 순으로 선택
print(r2)                  # iloc으로 고른 11행과 세 열 출력
print('------------------')  # 다음 결과와 구분

r3 = df.iloc[:11][['이벤트ID', '구역', '발생시각']]  # 첫 11행을 고른 뒤 열 이름으로 순서 지정
print(r3)                                         # 선택한 표 출력

# 16:02 · A구역의 세 열만 조회 (작성 중이던 따옴표와 괄호 보완)
r = df[df['구역'] == 'A구역'][['이벤트ID', '구역', '발생시각']]  # 행을 먼저 고르고 세 열 선택
print(r)                                                      # 조건에 맞는 표 출력

print('--------------------')  # 두 방식의 출력 구분

# 16:05 · loc으로 A구역의 세 열을 한 번에 조회
r2 = df.loc[df['구역'] == 'A구역', ['이벤트ID', '구역', '발생시각']]  # 행 조건과 열 목록을 함께 지정
print(r2)                                                          # 앞의 두 단계 조회 결과와 비교

# 16:11 · ex_loc.py · 행 이름이 있는 표 만들기
df = pd.DataFrame(                              # 새 실습 표로 df를 교체
    data=[[1, 'hong', 10], [2, 'park', 25],    # 첫 두 행의 번호, 이름, 나이
          [3, 'kim', 20], [4, 'park', 20],     # 세 번째와 네 번째 행
          [5, 'kim', 20], [6, 'lee', 20]],     # 다섯 번째와 여섯 번째 행
    index=['a1', 'a2', 'a3', 'a4', 'a5', 'a6'],  # 각 행에 붙일 이름
    columns=['no', 'name', 'age'])             # 세 열의 이름
# print(df)                                    # 변경 전 전체 표를 보려면 주석 해제
# print(df[['name', 'age']])                   # 이름과 나이 두 열만 선택

# 16:13 · 행과 열 이름으로 값 한 개 출력하기
data = df.loc['a4', 'name']  # a4 행과 name 열이 만나는 칸 선택
print(data)                  # 강사 화면 출력은 park
# print(df.loc['a1'])        # 열을 생략하면 a1 행 전체 선택

# 16:15 · a4 행의 이름만 수정하기
print('-------')               # 변경 전 이름과 수정 후 표 구분
df.loc['a4', 'name'] = 'kang'  # a4의 name 한 칸만 park에서 kang으로 변경
print(df)                      # a2는 park 그대로, a4만 kang

# 16:21 · 새 표에서 a3과 a4에 들어갈 자료 순서를 바꾼 예제
# 앞 실습을 보존하기 위해 강사 화면에서 바뀐 두 행만 반영
df.loc['a3'] = [4, 'park', 20]  # a3에 no 4인 자료 배치
df.loc['a4'] = [3, 'kim', 20]   # a4에 no 3인 자료 배치
data = df.loc['a4', 'name']     # 행 이름 a4의 name 조회
print(data)                     # 강사 화면 출력은 kim
print('-------')                # 출력 구분

# 16:22 · 문자열 열에 정수를 대입한 오류 예제 (실습이 멈추지 않도록 주석 처리)
# df.loc['a4', 'name'] = 100  # name은 문자열 열이므로 정수 100을 넣으면 TypeError
# print('-------')            # 오류로 실행되지 않음
# print(df)                   # 오류로 실행되지 않음

# 16:23 · 나이가 20인 행의 age만 조회 (강사 화면에서 주석 처리된 예제)
# result = df.loc[df['age'] == 20, 'age']  # 나이가 20인 행에서 age 열만 선택
# print(result)                            # 해당 행의 인덱스와 나이 출력

# 16:28 · 유형에서 띄어쓰기가 빠진 행 세기
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig', dtype={'작업자번호': 'string'})  # 이벤트 표 다시 읽기
print(df['유형'].value_counts())                 # 유형별로 몇 건인지 출력
target = df['유형'] == '안전모미착용'             # 띄어쓰기가 빠진 행만 표시
print('고치기 전:', target.sum(), '건')          # 표시된 행의 개수 출력
# df.loc[target, '유형'] = '안전모 미착용'        # 해당 행의 유형만 수정
# print('고친 뒤:', (df['유형'] == '안전모미착용').sum(), '건')  # 수정 후 다시 검사
# df['확인'] = '-'                              # 확인 열을 만들고 기본값 지정

# 16:29 · 유형 표기 통일 후 남은 오류 세기
df.loc[target, '유형'] = '안전모 미착용'         # 띄어쓰기가 빠진 5건만 수정
print('고친 뒤:', (df['유형'] == '안전모미착용').sum(), '건')  # 잘못된 표기가 남았는지 확인

# df['확인'] = '-'                                         # 확인 열에 기본값 넣기
# df.loc[df['구역'].isna(), '확인'] = '구역 확인 필요'       # 구역이 비어 있는 행만 표시
# print(df.loc[df['확인'] != '-', ['이벤트ID', '구역', '확인']])  # 표시한 행에서 세 열 출력

# 16:31 · 수정 후 유형별 건수 확인하고 새 열 만들기
print('--------------------------')  # 수정 전후 출력 구분
print(df['유형'].value_counts())      # 표기를 통일한 뒤 유형별 건수 다시 세기
df['확인'] = '-'                     # 모든 행에 기본값이 '-'인 확인 열 추가
print(df)                            # 새 열을 포함한 표 출력

# 16:32 · 위의 '확인' 대신 'check'를 쓰는 예시 (둘 중 하나만 사용)
# df["check"] = "-"  # 영문 이름으로 새 열을 만들고 모든 행에 '-' 넣기
# print(df)          # 표 오른쪽 끝에 check 열이 생겼는지 확인

# 16:35 · 구역이 비어 있는 행만 표시하기
df.loc[df['구역'].isna(), '확인'] = '구역 확인 필요'  # 구역이 비어 있는 행에만 문구 넣기
print(df.loc[df['확인'] != '-', ['이벤트ID', '구역', '확인']])  # 표시된 네 행의 세 열 출력

# 16:42 · 02_select.py 과제 풀이
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 전처리 전 원본 다시 읽기
cols = ["이벤트ID", "발생시각", "신뢰도"]                # 출력할 열 세 개
cond = (df["구역"] == "A구역") & (df["유형"] == "위험구역 침범")  # 두 조건 모두 충족
a = df.loc[cond, cols]                                  # 조건에 맞는 행과 세 열 선택
print("① A구역 침범:", len(a), "건")                    # 조건에 맞는 전체 건수
print(a.head(3))                                        # 앞 3행만 출력

# ② 화면 오른쪽이 잘려 조건 뒷부분은 미확인
# cond = df["구역"].isin(["B구역", "C구역"]) & (df["유형"] == "안전모 미착용")  # 화면에 보인 부분
# print("② B·C구역 안전모:", len(df[cond]), "건")         # 작업자번호가 있는 행만 세는 조건 확인 필요

# 16:49 · sort_test.py — 네 명의 국어와 영어 성적표 만들기
df = pd.DataFrame({                 # 열 이름과 값으로 성적표 만들기
    'name': ['a1', 'a2', 'a3', 'a4'],  # 학생 이름
    'kor': [90, 100, 80, 85],          # 같은 순서로 국어 점수 입력
    'eng': [100, 100, 80, 90]          # 같은 순서로 영어 점수 입력
})                                  # 4행 3열 표 완성
print(df)                           # 정렬 전 성적표 출력

# 16:54 · 국어 점수가 높은 순서로 정렬하기
df.sort_values(by='kor', ascending=False)  # 국어 점수 내림차순으로 새 표 반환, 원본은 유지

# 16:55 · 영어 점수 내림차순으로 정렬한 결과 출력하기
sort_df = df.sort_values(by='eng', ascending=False)  # 영어 점수가 높은 순서로 정렬한 표 저장
print(sort_df)                                       # 정렬된 성적표 출력

# 17:06 · 영어 동점자를 국어 점수로 정렬하기
sort_df = df.sort_values(by=['eng', 'kor'], ascending=[False, False])  # 영어가 높을수록 먼저, 동점이면 국어가 높은 순
print(sort_df)  # 두 기준으로 정렬한 성적표 출력

# 17:10 · 영어와 국어를 모두 오름차순으로 정렬하기
sort_df = df.sort_values(by=['eng', 'kor'], ascending=[True, True])  # 영어 오름차순, 동점이면 국어 오름차순
print(sort_df)  # 두 과목 모두 낮은 점수부터 정렬한 결과 출력

# 17:12 · 02_select.py ③~⑤ — 첫 행과 마지막 행, 작업자 기록, 인덱스 확인
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 성적표 실습 뒤 원본 이벤트 표 복원
print("③ 첫 행", df.iloc[0]["이벤트ID"], "/ 마지막 행", df.iloc[-1]["이벤트ID"])  # 처음과 끝의 ID 출력
worker = df.loc[df["작업자번호"] == "0052", ["이벤트ID", "발생시각", "유형"]]  # 0052번의 세 열 선택
print("④ 0052번:", len(worker), "건")  # 해당 작업자 기록 수 출력
# print(worker.sort_values(by="발생시각", ascending=True))  # 오름차순을 명시한 같은 표현
print(worker.sort_values("발생시각"))  # 기본값인 오름차순으로 정렬
print("⑤ iloc[1]:", a.iloc[1]["이벤트ID"], "/ 이름표 1이 있나:", 1 in a.index)  # ①의 두 번째 행과 인덱스 1 존재 여부 확인
print("정리: 걸러 내도 처음 이름표는 그대로 남아, 순서와 이름표가 달라진다.")  # 위치와 인덱스의 차이 설명

# 17:18 · 발생시각을 날짜와 시간으로 변환하기 (17:12에서 읽은 원본 df 사용)
print("바꾸기 전 빈칸:", df["발생시각"].isna().sum())  # 원본에서 이미 비어 있던 시각 수
one = pd.to_datetime(df["발생시각"], errors="coerce")  # 기본 방식으로 변환하고 실패하면 NaT로 표시
mixed = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 값마다 날짜 형식 판단
print("기본:", one.isna().sum(), "건이 NaT")   # 기본 방식의 결측 건수
print("mixed:", mixed.isna().sum(), "건이 NaT")  # 여러 형식을 허용한 뒤 결측 건수
df["시각"] = mixed  # 원본 발생시각은 남기고 변환 결과를 새 열에 저장
print(df.loc[df["시각"].isna(), ["이벤트ID", "발생시각", "시각"]])  # 변환 후 비어 있는 행만 비교

# 17:23 · 원본 열의 자료형과 발생시각 앞 5개 확인하기
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig', dtype={'작업자번호': str})  # 변환 전 7열 원본 다시 읽기
print(df.info())                 # 열별 자료형과 값이 있는 행 수 출력 후 반환값 None 표시
print(df['발생시각'].head())     # 원본 발생시각 앞 5개 출력

# 17:36 · 시각에서 시, 연도, 월 따로 출력하기
print(mixed.isna().sum())   # 17:18에 변환한 날짜 중 결측값 개수 출력
df['시각'] = mixed          # 다시 읽은 원본 표에 변환한 시각 열 추가
print(df['시각'].dt.hour)   # 각 기록에서 시만 추출 (0~23)
print(df['시각'].dt.year)   # 연도만 추출
print(df['시각'].dt.month)  # 월만 추출 (1~12)

# 17:39 · 날짜를 월-일 형식으로 출력하기
print(df['시각'].dt.strftime('%m-%d'))  # 월과 일을 두 자리씩 표시한 문자열 출력
