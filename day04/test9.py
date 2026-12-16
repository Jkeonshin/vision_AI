workers = ["김안전", "이작업", "박관리"]

scores = [85, 90, 77]



for name, score in zip(workers, scores):
    print(f"{name} : {score}")